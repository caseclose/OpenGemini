# OpenGemini

**An independent archive of Gemini model leaks, code and weight claims.**
[中文](README.zh-CN.md) · [Incident timeline](reports/incident.md) · [Code & models](reports/resources.md) · [GGUF analysis](reports/gguf.md) · [Submit evidence](https://github.com/caseclose/OpenGemini/issues/new/choose)

## Gemini 4 Carbon & Hydrogen

**Last checked 2026-12-30 UTC.** Google confirmed that an attacker copied code from versions of both models on December 24–25. Whether the attacker obtained trained weights remains unknown. We have found no authenticated public copy of the stolen code or either checkpoint.

| Question | Finding | Evidence |
| --- | --- | --- |
| Was code copied? | **Confirmed** for versions of both models. The components and build IDs are undisclosed. | [Google](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) · [Alphabet 8-K, Item 1.05](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm) |
| Do the reported 4.23 TiB screenshots prove a release? | **Unverified.** A screenshot gives no reliable chain of custody. | [Claim history](reports/incident.md#the-multi-terabyte-claim) |
| Do the two 16 GB GGUF uploads look genuine? | **Strong evidence against.** Every vocabulary entry is a numbered placeholder in both files. | [Header comparison](reports/gguf.md) · [JSON](data/inventory.json) |
| What source code is available? | Public SDK code, a cookbook and a community prompt record predate or sit outside the incident. | [Pinned source links](reports/resources.md) |

## What we found in the two GGUF files

Both uploads declare **32,000 tokens**. Every entry from `token_0` to `token_31999` matches its position exactly. They also share the same 228 tensor names, shapes, types and offsets. The two full-file digests reported by the host differ.

We read **611,264 bytes per file**. That covers the metadata and tensor directory. We did not download the tensor payloads or run the models. These results apply to [two specific revisions](reports/gguf.md), independently of the much larger files described on social media.

## Reproduce the checks

Python 3.9+ with the standard library. No account, API key or GPU required.

```sh
git clone https://github.com/caseclose/OpenGemini.git
cd OpenGemini
python3 -m unittest discover -s tests   # offline
python3 tools/recheck.py --headers      # online, six manifests and two bounded reads
```

For a local GGUF v3 file, run `python3 tools/gguf.py path/to/file.gguf`. The tool prints a metadata summary. It cannot establish authorship or certify a file as safe.

## Contribute

[Open a report](https://github.com/caseclose/OpenGemini/issues/new/choose) with a public source, a date and a specific claim. See [how we review evidence](CONTRIBUTING.md). The [inventory](data/inventory.json) records pinned revisions, filenames, sizes and available digests, including two official **Gemma** checkpoints for comparison.

[MIT](LICENSE) covers original work here. Linked resources retain their own terms. Independent of Google, Google DeepMind and the [openGemini database](https://github.com/openGemini/openGemini).
