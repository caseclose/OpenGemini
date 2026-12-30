"""Compare public Hugging Face metadata with the pinned inventory."""
import argparse
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

from gguf import compare_prefix, inspect

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://huggingface.co"


def check(row, headers):
    repo, revision = row['repo'], row['revision']
    if not (re.fullmatch(r'[\w.-]+/[\w.-]+', repo) and re.fullmatch('[0-9a-f]{40}', revision)):
        raise ValueError("bad repository or revision")
    with urlopen(f'{HOST}/api/models/{repo}/revision/{revision}?blobs=true', timeout=25) as res:
        data = json.loads(res.read(2**20))
    files = {s['rfilename']: (s['size'], s.get('lfs', {}).get('sha256'))
             for s in data['siblings']}
    expected = {s['path']: (s['bytes'], s.get('lfs_sha256')) for s in row['files']}
    if data['sha'] != revision or expected != files:
        raise ValueError("file list, length, revision or reported digest changed")
    if 'revision_time' in row and data['lastModified'] != row['revision_time']:
        raise ValueError("Hub revision time differs")
    if not headers or 'gguf' not in row:
        return "manifest"

    path, = [name for name in files if name.endswith('.gguf')]
    size = row['prefix_bytes']
    if not 0 < size <= 1024 * 1024 or not re.fullmatch(r'[\w.-]+', path):
        raise ValueError("invalid prefix request")
    req = Request(f'{HOST}/{repo}/resolve/{revision}/{path}?download=false',
                  headers={'Range': f'bytes=0-{size - 1}', 'Accept-Encoding': 'identity'})
    with urlopen(req, timeout=25) as res:
        interval = f'bytes 0-{size - 1}/{files[path][0]}'
        if res.status != 206 or res.headers.get('Content-Range') != interval:
            raise ValueError("server did not return the requested range")
        raw = res.read(size)
    if len(raw) != size or hashlib.sha256(raw).hexdigest() != row['prefix_sha256']:
        raise ValueError("prefix digest mismatch")
    if 'unlabelled_sha256' not in row:
        if inspect(io.BytesIO(raw)) != row['gguf']:
            raise ValueError("parsed metadata differs")
        return "manifest + header"
    report, body = compare_prefix(raw)
    if report != row['gguf']:
        raise ValueError("parsed metadata differs")
    digest = hashlib.sha256(body).hexdigest()
    if len(body) != row['unlabelled_bytes'] or digest != row['unlabelled_sha256']:
        raise ValueError("header comparison differs")
    return f"manifest + header | excluding labels: {len(body)} bytes, SHA-256 {digest}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--headers', action='store_true',
                        help='also fetch bounded byte ranges for the two GGUF records')
    args = parser.parse_args()
    failed = False
    for row in json.loads((ROOT / 'data/inventory.json').read_text()):
        try:
            result = check(row, args.headers)
            print(f"OK   {row['repo']}  {result}")
        except (OSError, KeyError, ValueError) as error:
            failed = True
            print(f"FAIL {row['repo']}  {error}", file=sys.stderr)
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
