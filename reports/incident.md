# The December 2026 Gemini incident

[OpenGemini](../README.md) / Incident timeline · Reviewed 2026-12-30 UTC

## Timeline

| Date (2026) | Event | What it establishes |
| --- | --- | --- |
| Oct 13 | DeepMind published the [Argon card](https://deepmind.google/models/model-cards/gemini-4-argon/). | It describes a sparse mixture-of-experts transformer with multimodal inputs. |
| Nov 10 | [Carbon card](https://deepmind.google/models/model-cards/gemini-4-carbon/) | Carbon builds on Argon. The card points to Argon for architecture details. |
| Nov 12 | [Hydrogen card](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) | Hydrogen adapts Carbon. Both cards describe up to 1M tokens of combined context. |
| Nov 17 | [Carbon](https://huggingface.co/crosbylegal/gemini-4-carbon/tree/c1ff1f3f7feba73630a0bdff0d1d3b481d4ea283) and [Hydrogen](https://huggingface.co/crosbylegal/gemini-4-hydrogen/tree/efa056d9d183a7ca5e9af660528d1514f24c8f7c) evaluation entries appeared. | Each pinned revision contains a README, Git attributes and RedlineBench results. Neither lists weights. |
| Dec 10 | A third party attributed a system prompt to the Gemini app. | The claim predates the incident. Its attribution and connection to any checkpoint remain unverified. |
| Dec 24–25 | An attacker accessed a standalone cloud test environment. | Google says a weakness involving an employee credential enabled the attacker to copy code from versions of Hydrogen and Carbon. |
| Dec 29 | [Google published its account](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) and [Alphabet filed Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm). | Item 1.05 describes the same incident. These are two disclosures from the same corporate group. |
| Dec 29 UTC | Two [GGUF uploads](gguf.md) appeared under the same third-party account. | The account used both model names. No provenance connects the files to the intrusion. |
| Dec 30 UTC | OpenGemini compared both header regions. | Both vocabularies consist entirely of numbered placeholders. A [second comparison](gguf.md#byte-comparison) found byte-for-byte agreement through the tensor directory after excluding two label values and their lengths. |

## What the disclosure leaves open

Google used the phrase **“copies of code”**. Neither disclosure identifies a source repository, programming language, training or serving component, checkpoint, amount copied, build number or public distribution channel. [VentureBeat](https://venturebeat.com/security/an-attacker-copied-gemini-4-code-from-a-google-test-environment-here-are-3-security-checks-for-yours) also flags the unanswered weights question.

At disclosure Google reported that it had blocked access and had seen no indication of tampering, insider involvement, access to other models or unauthorized access to training, customer or user data. That account describes the investigation at the time. A later finding could change it.

## Law enforcement reporting

Google disclosed cooperation with law enforcement without naming an agency. The [Financial Times](https://www.ft.com/content/85a8f4da-e83f-4b60-8903-e438df930d54) reported FBI involvement. [Decrypt](https://decrypt.co/385781/fbi-investigates-hack-stole-code-google-most-powerful-ai-model) and [Phoenix](https://tech.ifeng.com/c/8zGiCrf2yvM) both attribute the story to the FT and report that the FBI declined to confirm or deny the investigation. We count this as one reporting chain. It adds no evidence about which files left the environment.

## The multi-terabyte claim

[An aggregation of the circulating posts](https://agihunt.info/story/1a2c2448698274f37e9804bd2a0) describes a screenshot showing 4.23 TiB and a separate claim of roughly 4.5 TB. [Community discussion](https://www.reddit.com/r/GeminiAI/comments/1yww3ai/the_leaked_gemini_weights_are_a_hoax_sources/) challenges the source. Both are useful for tracing the rumor. Neither provides an authenticated manifest or independent file inspection.

4.23 TiB converts to approximately 4.65 decimal TB. Similar figures can refer to one story retold in different units. The two files we inspected are about 16 GB **each**. Findings about those files cannot settle this larger claim.

To update the record, distinguish three questions. Did weights leave Google? Did someone publish a copy? Can a particular file be linked to that copy? A first-party incident update could answer the first question alone. The third needs independently verifiable provenance, ideally an authenticated manifest tied to the affected build.


## Public verification sweep

**Checked 2027-01-01 UTC.** We searched for independent, public corroboration of the multi-terabyte weight-release claim, including the claimed listing and the two incompatible screenshot quantities described above. We found no independently inspectable public manifest, file set or reproducible download that links weights to the December incident. The conflicting quantities further weaken the screenshots as evidence, but this is a negative public-evidence result, not proof that weights were not taken.

**Method and limits.** The sweep used ordinary web and public-index searches only; it did not open, download, execute or mirror suspected leak material, and it did not treat search absence as evidence about Google's private systems. A future first-party disclosure or independently authenticated file could change this assessment.
