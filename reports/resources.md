# Code, prompts and model weights

[OpenGemini](../README.md) / Resource index · Reviewed 2026-12-30 UTC

## Gemini 4

No public training or inference source tree reviewed here has an authenticated connection to the [December incident](incident.md). These links identify public client code and examples.

| What to inspect | Pinned source | Scope |
| --- | --- | --- |
| Model identifiers | [Python Gen AI SDK, lines 78–84](https://github.com/googleapis/python-genai/blob/bbd1aae3a03a89c1aa1e3aaf3db0f2d30a68cf1e/google/genai/_gaos/types/interactions/model.py#L78-L84) | The SDK recognizes `gemini-4-carbon` and `gemini-4-hydrogen`. |
| Request construction | [Python client, generate_content](https://github.com/googleapis/python-genai/blob/bbd1aae3a03a89c1aa1e3aaf3db0f2d30a68cf1e/google/genai/models.py#L6084) | Client-side generation logic. Inference runs on a remote service. |
| Thinking controls | [Google cookbook, JavaScript](https://github.com/google-gemini/cookbook/blob/f4671addda4dcb866bee3f645ae600961adcce93/quickstarts-js/Get_Started.js#L175-L192) | Example of model-specific thinking levels for Carbon and Hydrogen. |
| Safety and security | [Gemini 4 Carbon Safety & Security Report](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf) | Google DeepMind's official report says evaluations generally omit out-of-model production safeguards to measure intrinsic behavior; production deployments add inference-time safeguards. It is a safety/method source, not evidence that any leak artifact is authentic. |

**Prompt attribution.** A [December 10 claim](incident.md#timeline) about an app prompt predates the incident. We could not verify its origin or permission to redistribute it. We omit the text and its location.

**Weight claims.** See the [two GGUF inspections](gguf.md) and the [multi-terabyte screenshot claim](incident.md#the-multi-terabyte-claim). Two other similarly named Hub entries contain only [evaluation results and documentation](incident.md#timeline). The inventory includes all four records.

## Gemma 4 for comparison

Google publishes **Gemma** as a separate model family. These checkpoints serve as reference examples of weight distributions with configuration, tokenizers and model files. They provide no evidence about Gemini's parameter count or implementation.

| Official repository | Weight layout | Code to read alongside |
| --- | --- | --- |
| [Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37) | One safetensors file | [Transformers implementation](https://github.com/huggingface/transformers/blob/312d00aad03056da5ae56c1302b5db594b92e711/src/transformers/models/gemma4/modeling_gemma4.py) |
| [Gemma 4 26B A4B IT](https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52) | Two shards and an index | [DeepMind mixture-of-experts module](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/gemma/gm/nn/gemma4/_moe.py#L89) |

The two Google model cards list Apache-2.0. Consult the upstream terms for each resource. [Inventory JSON](../data/inventory.json) records the sizes and host-provided digests without mirroring weights.
