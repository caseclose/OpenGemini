import io
import json
import re
import struct
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import recheck
from tools.gguf import compare_prefix, inspect, MAX_BYTES

ROOT = Path(__file__).resolve().parents[1]


def string(value):
    return struct.pack('<Q', len(value)) + value


def fixture(tokens, width=4):
    header = struct.pack('<4sIQQ', b'GGUF', 3, 1, 1)
    field = string(b'tokenizer.ggml.tokens') + struct.pack('<IIQ', 9, 8, len(tokens))
    directory = string(b'output') + struct.pack('<IQIQ', 1, width, 1, 0)
    return header + field + b''.join(map(string, tokens)) + directory


class HeaderTests(unittest.TestCase):
    def test_label_comparison(self):
        def labelled(name, token=b'token_0', width=4):
            raw = fixture([token], width)
            fields = b''.join(string(key) + struct.pack('<I', 8) + string(value)
                              for key, value in [(b'general.description', name + b' test'),
                                                 (b'general.name', name)])
            return raw[:16] + struct.pack('<Q', 3) + fields + raw[24:]

        def body(raw):
            return compare_prefix(raw)[1]

        sample = body(labelled(b'Carbon'))
        self.assertEqual(sample, body(labelled(b'Hydrogen') + b'padding'))
        self.assertNotEqual(sample, body(labelled(b'Carbon', token=b'token_1')))
        self.assertNotEqual(sample, body(labelled(b'Carbon', width=5)))
        with self.assertRaises(ValueError):
            body(fixture([]))

    def test_placeholders_and_stop(self):
        raw = fixture([b'token_0', b'token_1', b'token_03', b'word'])
        stream = io.BytesIO(raw + b'payload')
        result = inspect(stream)
        self.assertEqual(result['vocabulary'], dict(entries=4, exact_index_placeholders=2))
        self.assertEqual(stream.tell(), len(raw))

    def test_layout(self):
        def digest(tokens, width=4):
            return inspect(io.BytesIO(fixture(tokens, width)))['layout_sha256']
        self.assertEqual(digest([]), digest([b'a']))
        self.assertNotEqual(digest([]), digest([], 5))

    def test_bad_header(self):
        raw = fixture([])
        for bad in (b'BAD!' + raw[4:], raw[:-1], raw[:4] + struct.pack('<I', 2)):
            with self.assertRaises(ValueError):
                inspect(io.BytesIO(bad))

    def test_size_cap(self):
        with self.assertRaisesRegex(ValueError, 'limit'):
            inspect(io.BytesIO(fixture([])[:24] + struct.pack('<Q', MAX_BYTES + 1)))


class ArchiveTests(unittest.TestCase):
    def test_inventory(self):
        rows = json.loads((ROOT / 'data/inventory.json').read_text())
        self.assertTrue(rows)
        self.assertEqual(len(rows), len({(r['repo'], r['revision']) for r in rows}))
        for row in rows:
            self.assertRegex(row['revision'], r'^[0-9a-f]{40}$')
            self.assertTrue(row['files'])
            for entry in row['files']:
                self.assertGreaterEqual(entry['bytes'], 0)
                if 'lfs_sha256' in entry:
                    self.assertRegex(entry['lfs_sha256'], r'^[0-9a-f]{64}$')
            if 'gguf' in row:
                recheck.reviewed_header(row)
                self.assertRegex(row['prefix_sha256'], r'^[0-9a-f]{64}$')
                self.assertLessEqual(row['gguf']['directory_end'], row['prefix_bytes'])
                self.assertLessEqual(row['prefix_bytes'], 1024**2)

    @patch.object(recheck, 'urlopen')
    def test_unreviewed_header_blocked_before_network(self, fetch):
        rows = json.loads((ROOT / 'data/inventory.json').read_text())
        row = next(r for r in rows if 'gguf' in r)
        for change in (dict(repo='example/unknown'), dict(revision='0' * 40),
                       dict(files=[dict(path='other.gguf')]),
                       dict(prefix_bytes=row['prefix_bytes'] + 1)):
            with self.subTest(change=change):
                with self.assertRaisesRegex(ValueError, 'outside reviewed scope'):
                    recheck.check({**row, **change}, headers=True)
        fetch.assert_not_called()

    def test_local_links(self):
        for page in ROOT.rglob('*.md'):
            for href in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding='utf-8')):
                if href.startswith('https://'):
                    continue
                path, _, anchor = href.partition('#')
                target = page.parent / path if path else page
                self.assertTrue(target.is_file(), (page, href))
                if anchor:
                    headings = re.findall(r'^#+ (.+)$', target.read_text(), re.M)
                    self.assertIn(anchor, [h.lower().replace(' ', '-') for h in headings])
