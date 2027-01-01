# Model card audit: Qwen3-4B-Instruct-2507

**Audit status:** Historical technical review. This checkpoint was subsequently used in the completed exploratory study; the document records the model-card checks made before collection.  
**Audit date:** 2026-12-08

## Identity and provenance

| Field | Verified information |
|---|---|
| Repository | `Qwen/Qwen3-4B-Instruct-2507` |
| Publisher | Qwen |
| Model type | Causal language model |
| Parameters | 4.0 billion (3.6B non-embedding) |
| Architecture | Qwen3ForCausalLM |
| Layers | 36 |
| Attention | 32 query heads, 8 key/value heads (GQA) |
| Native maximum context | 262,144 tokens |
| Published tensor type | BF16 |
| Repository file size | 8.06 GB |
| Weight files | Three sharded Safetensors files |
| Licence tag | Apache-2.0 |
| Audited immutable revision | `cdbee75f17c01a7cc42f958dc650907174af0554` |

Primary source: official Hugging Face model card and repository files:
- https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/commit/cdbee75f17c01a7cc42f958dc650907174af0554

## What the specifications mean

The repository's 8.06 GB figure is the size of the downloadable repository files, not a guarantee that the model will use exactly 8.06 GB of GPU memory after loading. Runtime memory is also needed for inputs, generated tokens, temporary calculations, and the attention cache.

The advertised 262,144-token context is a maximum capability, not a requirement. The study's short prompts and standardised context do not require anything close to that limit. A much smaller context limit should be configured during feasibility testing to avoid wasting GPU memory.

The published checkpoint tensor type is BF16. The Kaggle feasibility run detected a Tesla T4 with 14.56 GiB total VRAM and a separate live snapshot showed 14.46 GiB free before model loading. These facts alone do not prove that an unquantised checkpoint will load or run successfully on that GPU.

## Preliminary assessment

**Potentially suitable, subject to inference testing.**

Reasons:
- 4B parameter scale is a reasonable first candidate for a 14.56 GiB GPU.
- The model is instruction-tuned and supports conversational prompting.
- The repository exposes an Apache-2.0 licence file and licence tag.
- The model card documents the Transformers loading path and warns that older Transformers versions may not recognise Qwen3.

Unresolved:
1. Actual loadability and generation stability on the Kaggle Tesla T4.
2. Appropriate precision or quantisation approach.
3. Transformers, Accelerate, and any quantisation-library versions to pin.
4. GPU memory use at a short, fixed context and output length.
5. Generation latency and Kaggle session/quota suitability.
6. Whether the chosen precision/quantisation is acceptable for the study and how it will be reported.

## Reproducibility rule

Use the immutable revision above for any subsequent technical test. Do not use the moving `main` branch for recorded runs. Record the model revision, tokenizer revision, library versions, dtype/quantisation, context limit, generation settings, and runtime details with every test.

## Decision

**No model download or inference has yet been authorised by this audit.** Qwen3-4B-Instruct-2507 remains a first candidate, not a final selected model. A bounded, non-study technical loading test may be planned after the runtime and precision choice are reviewed. No pilot or confirmatory self-report data are to be collected at this stage.
