"""Summarize a little-endian GGUF v3 header without loading tensor data."""
import argparse
import hashlib
import io
import json
import math
import struct
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024
FORMATS = {0: 'B', 1: 'b', 2: 'H', 3: 'h', 4: 'I', 5: 'i', 6: 'f',
           7: '?', 10: 'Q', 11: 'q', 12: 'd'}


class Reader:
    def __init__(self, stream):
        self.stream = stream
        self.offset = 0

    def take(self, size):
        if self.offset + size > MAX_BYTES:
            raise ValueError("metadata exceeds 8 MiB limit")
        raw = self.stream.read(size)
        if len(raw) != size:
            raise ValueError("truncated header")
        self.offset += size
        return raw

    def num(self, fmt):
        return struct.unpack('<' + fmt, self.take(struct.calcsize('<' + fmt)))[0]

    def string(self):
        return self.take(self.num('Q'))

    def scalar(self, kind):
        if kind == 8:
            return self.string()
        if kind not in FORMATS:
            raise ValueError("unknown type or nested array")
        return self.num(FORMATS[kind])


def inspect(stream, *, label_spans=None):
    r = Reader(stream)
    if r.take(4) != b'GGUF' or r.num('I') != 3:
        raise ValueError("expected little-endian GGUF v3")
    count, fields = r.num('Q'), r.num('Q')
    if not 0 < count <= 50000 or fields > 4096:
        raise ValueError("invalid or unsupported counts")
    meta = {}
    vocab = None
    for _ in range(fields):
        key, kind = r.string().decode(), r.num('I')
        if key in meta:
            raise ValueError("duplicate field")
        if kind != 9:
            value_start = r.offset
            val = r.scalar(kind)
            if label_spans is not None and kind == 8 and key in ('general.name', 'general.description'):
                label_spans.append((value_start, r.offset))
            meta[key] = val.decode(errors='replace') if kind == 8 else val
            continue
        meta[key] = None
        subtype, n = r.num('I'), r.num('Q')
        if n > 500000:
            raise ValueError("array too long")
        tokens = key == 'tokenizer.ggml.tokens' and subtype == 8
        matches = 0
        for i in range(n):
            item = r.scalar(subtype)
            if tokens and item == f'token_{i}'.encode():
                matches += 1
        if tokens:
            vocab = dict(entries=n, exact_index_placeholders=matches)

    start = r.offset
    tensors = {}
    for _ in range(count):
        name, rank = r.string().decode(), r.num('I')
        if name in tensors or not 1 <= rank <= 4:
            raise ValueError("duplicate name or invalid tensor rank")
        shape = [r.num('Q') for _ in range(rank)]
        tensors[name] = (shape, r.num('I'), r.num('Q'))
    layout = json.dumps(tensors, sort_keys=True, separators=(',', ':')).encode()
    arch = meta.get('general.architecture')
    return dict(architecture=arch, name=meta.get('general.name'),
                blocks=meta.get(f'{arch}.block_count'),
                context=meta.get(f'{arch}.context_length'),
                embedding=meta.get(f'{arch}.embedding_length'),
                vocabulary=vocab, tensors=count,
                elements=sum(math.prod(t[0]) for t in tensors.values()),
                tensor_types=sorted({t[1] for t in tensors.values()}),
                directory_start=start, directory_end=r.offset,
                layout_sha256=hashlib.sha256(layout).hexdigest())


def compare_prefix(raw):
    """Keep every byte through the tensor directory except two length-prefixed labels."""
    spans = []
    report = inspect(io.BytesIO(raw), label_spans=spans)
    if len(spans) != 2:
        raise ValueError("comparison requires both GGUF label strings")
    (a, b), (c, d) = spans
    return report, raw[:a] + raw[b:c] + raw[d:report['directory_end']]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    try:
        with args.file.open('rb', buffering=0) as stream:
            print(json.dumps(inspect(stream), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
