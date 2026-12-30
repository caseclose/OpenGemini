# Two Gemini 4 uploads with 32,000 placeholder tokens each

[OpenGemini](../README.md) / File analysis · 2026-12-30 UTC

**Assessment — likely synthetic model packages.** Neither upload provides credible evidence of a usable Gemini 4 checkpoint. The strongest observation is the complete substitution of numbered labels for a text vocabulary. We have no evidence identifying the origin or values of the tensors.

## Pinned observations

| Metadata | [Carbon upload](https://huggingface.co/gptforfree/gemini-4-carbon/tree/d1f09e0e2979dfd8167c3d22415acddb139fdb42) | [Hydrogen upload](https://huggingface.co/gptforfree/gemini-4-hydrogen/tree/3007df8a4b268b02f74ff8439ca890953022b774) |
| --- | ---: | ---: |
| File length in bytes | 16,002,355,776 | 16,002,355,776 |
| GGUF version | 3 | 3 |
| Architecture field | `llama` | `llama` |
| Context | 2,048 | 2,048 |
| Blocks / embedding width | 25 / 5,056 | 25 / 5,056 |
| Exact `token_{index}` matches | 32,000 / 32,000 | 32,000 / 32,000 |
| Tensors / declared elements | 228 / 8,000,872,256 | 228 / 8,000,872,256 |
| Tensor directory end (exclusive) | 611,250 | 611,254 |
| Host-reported SHA-256, shortened | `123dabb36b40…` | `680610fbfe8e…` |

## Byte comparison

The Hub records the [Carbon upload](https://huggingface.co/gptforfree/gemini-4-carbon/commit/d1f09e0e2979dfd8167c3d22415acddb139fdb42) at 22:27:54 UTC and the [Hydrogen upload](https://huggingface.co/gptforfree/gemini-4-hydrogen/commit/3007df8a4b268b02f74ff8439ca890953022b774) at 22:29:48 UTC on December 29, 2026. The **114 seconds** separate two commits. The times do not measure transfer duration or establish when the files were created.

We compared the raw bytes from offset zero through each tensor directory. Both `general.name` and `general.description` change from Carbon to Hydrogen. Removing only these two string values and their eight-byte length prefixes leaves **611,171 identical bytes** per file, including metadata keys, type tags, token bytes and the original ordered tensor directory. This comparison ends before the 14 and 10 alignment bytes respectively.

The match extends beyond the layout check, which sorts the directory and omits the vocabulary. It supports a shared packaging process. It cannot identify the source of the tensors or tell whether their values match. Even a label change alone could cause the host's whole-file digests to differ.

Run `python3 tools/recheck.py --headers` to check both commit times against the pinned Hub metadata and reproduce the two equal SHA-256 digests over the retained bytes.

```text
875ad66be18eb70e4331988d2e6f1111b6cc0d9ea7aca28366c42180fe95fa9e
```

## Why the vocabulary matters

For every index *i* we compared the raw entry with the UTF-8 bytes of `token_` followed by the decimal digits of *i*. All 64,000 comparisons across both files matched. There are no ordinary word pieces in either embedded list. An external tokenizer could theoretically supply a mapping, but neither pinned file list includes one.

The common tensor directory also deserves scrutiny. Its fingerprint covers names, dimensions, type codes and relative offsets. Shared layouts are possible across genuine related models. This test says nothing about whether the tensor values match. A self-declared author field or an uploader's license tag cannot establish provenance.

The [official model cards](incident.md) describe multimodal models with a much larger context window. A conversion can change metadata or context settings, so the mismatch alone is weak evidence. No exact tensor dimensions for the affected builds are available in the cited disclosures.

## Method

1. Request the six pinned Hub manifests in [inventory.json](../data/inventory.json) and compare paths, file lengths and available LFS digests. The two Gemma repositories provide public examples of an actual checkpoint listing.
2. With `--headers`, request only bytes `0–611263` for each of the two GGUF revisions. Require HTTP 206 and an exact Content-Range. Hash the returned prefix and parse the GGUF directory in memory.
3. Serialize the map from tensor name to `[shape, type, offset]` as compact, key-sorted JSON. Both layout SHA-256 values equal `9bbaabf19259e7c1bec72ba000987b1dafa3930be77527504f8a8d95b0d14f3a`.
4. Compare the parsed report and prefix digest to the saved record. Full-file `lfs_sha256` values come from the Hub API. We computed `prefix_sha256`, `layout_sha256` and `unlabelled_sha256` locally.

```sh
python3 tools/recheck.py --headers
```

[Parser](../tools/gguf.py) · [Online comparison](../tools/recheck.py) · [File inventory](../data/inventory.json)

The parser supports a bounded subset of little-endian GGUF v3. Large headers, nested arrays and unsupported formats can fail. A failed fetch can mean a repository moved, access changed or a server ignored byte ranges. It does not prove any claim about authenticity.
