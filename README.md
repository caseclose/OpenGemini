<div align="center">

# OpenGemini

**An independent research project tracking public disclosures, verifying Gemini model leak claims, and analyzing model provenance through reproducible experiments.**

[![Archive checks](https://github.com/caseclose/OpenGemini/actions/workflows/tests.yml/badge.svg)](https://github.com/caseclose/OpenGemini/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/github/license/caseclose/OpenGemini)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](#reproduce)
[![Last commit on main](https://img.shields.io/github/last-commit/caseclose/OpenGemini/main?color=0A66C2)](https://github.com/caseclose/OpenGemini/commits/main/)

[中文](README.zh-CN.md)
·
[Incident timeline](reports/incident.md)
·
[Code and models](reports/resources.md)
·
[GGUF analysis](reports/gguf.md)
·
[Submit public evidence](https://github.com/caseclose/OpenGemini/issues/new/choose)

</div>

> OpenGemini has no affiliation with Google, Google DeepMind, Alphabet or the [openGemini time-series database](https://github.com/openGemini/openGemini). We publish findings and do not host or solicit leaked material.
>
> [Scope and disclaimer](DISCLAIMER.md) · [Corrections and removal](TAKEDOWN.md) · [Report a vulnerability](SECURITY.md)

Our December 2026 Gemini 4 investigation separates what Google disclosed from what we measured and what remains unverified.

## Contents

- [Status](#status)
- [Findings](#findings)
- [GGUF inspection](#gguf-inspection)
- [Reproduce](#reproduce)
- [Archive map](#archive-map)
- [Contribute](#contribute)
- [License](#license)

## Status

**Last checked 2027-01-01 UTC.** Google confirmed that an attacker copied code from versions of Gemini 4 Carbon and Hydrogen on December 24–25. Whether the attacker obtained trained weights remains unknown. We have found no authenticated public copy of the stolen code or either checkpoint.

**Dec 30 update.** The two GGUF upload commits were 114 seconds apart. After removing the encoded name and description values, [all 611,171 remaining bytes](reports/gguf.md#byte-comparison) through the end of the tensor directory match. This supports a shared packaging process. The tensor values remain untested.

## Findings

| Question | Finding | Evidence |
| --- | --- | --- |
| Was code copied? | **Confirmed** for versions of both models. The components and build IDs are undisclosed. | [Google](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) · [Alphabet 8-K, Item 1.05](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm) |
| Do the reported 4.23 TiB screenshots prove a release? | **No independently verifiable public release found.** The circulating screenshots have inconsistent quantities and no reliable chain of custody; this does not prove that weights were not taken. | [Claim history](reports/incident.md#the-multi-terabyte-claim) · [Verification sweep](reports/incident.md#public-verification-sweep) |
| Can we authenticate the two 16 GB GGUF uploads? | **Provenance unverified.** Every vocabulary entry in both files is a numbered placeholder. | [Header comparison](reports/gguf.md) · [JSON](data/inventory.json) |
| What source code is available? | Google publishes client SDKs and cookbook examples. Neither establishes access to the affected model code. | [Pinned source links](reports/resources.md) |

## GGUF inspection

Both uploads declare **32,000 tokens**. Every entry from `token_0` to `token_31999` matches its position exactly. They also share the same 228 tensor names, shapes, types and offsets. The two full-file digests reported by the host differ.

We read **611,264 bytes per file**. That covers the metadata and tensor directory. We did not download the tensor payloads or run the models. These results apply to [two specific revisions](reports/gguf.md), independently of the much larger files described on social media.

| Observation | Carbon upload | Hydrogen upload |
| --- | ---: | ---: |
| File length | 16,002,355,776 bytes | 16,002,355,776 bytes |
| Architecture / context / blocks | `llama` / 2,048 / 25 | `llama` / 2,048 / 25 |
| Exact `token_{index}` matches | 32,000 / 32,000 | 32,000 / 32,000 |
| Tensors | 228 | 228 |
| Host-reported SHA-256 | `123dabb36b40…` | `680610fbfe8e…` |

## Reproduce

Python 3.9+ with the standard library. No account, API key or GPU required.

```sh
git clone https://github.com/caseclose/OpenGemini.git
cd OpenGemini
python3 -m unittest discover -s tests   # offline
python3 tools/recheck.py --headers      # online, six manifests and two bounded reads
```

| Command | Network | What it checks |
| --- | --- | --- |
| `python3 -m unittest discover -s tests` | Offline | Parser fixtures, inventory shape, and local Markdown links |
| `python3 tools/recheck.py` | Online | Six pinned Hugging Face manifests in [`data/inventory.json`](data/inventory.json) |
| `python3 tools/recheck.py --headers` | Online | The same manifests, plus bytes `0–611263` of each GGUF revision |
| `python3 tools/gguf.py path/to/file.gguf` | Offline | A metadata summary of one local little-endian GGUF v3 file |

```mermaid
flowchart LR
  inventory[Pinned inventory] --> manifests[Manifest check]
  manifests --> headers{headers flag}
  headers -->|off| report[Print result]
  headers -->|on| prefix[Read 611264 bytes]
  prefix --> parse[Parse GGUF v3 header]
  parse --> compare[Compare digest and layout]
```

For a local GGUF v3 file, run `python3 tools/gguf.py path/to/file.gguf`. The tool prints a metadata summary. It cannot establish authorship or certify a file as safe. The parser supports a bounded subset of little-endian GGUF v3; large headers, nested arrays and unsupported formats can fail.

## Archive map

| Path | Role |
| --- | --- |
| [`reports/incident.md`](reports/incident.md) | Timeline, disclosure limits, and the multi-terabyte claim |
| [`reports/resources.md`](reports/resources.md) | Pinned SDK, cookbook and Gemma comparison links |
| [`reports/gguf.md`](reports/gguf.md) | Header comparison for the two 16 GB uploads |
| [`data/inventory.json`](data/inventory.json) | Pinned revisions, filenames, sizes and available digests |
| [`tools/recheck.py`](tools/recheck.py) | Online comparison against the inventory |
| [`tools/gguf.py`](tools/gguf.py) | Local GGUF v3 header summary |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Evidence labels and review rules |

The inventory also records two official **Gemma** checkpoints for comparison. Gemma and Gemini are separate model families.

## Contribute

Read the [contribution rules](CONTRIBUTING.md) before [submitting public evidence](https://github.com/caseclose/OpenGemini/issues/new/choose). Include a date, a specific claim and a source you can share. Keep suspected leaks, access instructions and sensitive information out of issues and pull requests. See [corrections and removal](TAKEDOWN.md) for rights or privacy concerns.

## License

[MIT](LICENSE) covers original work here. Linked resources retain their own terms.
