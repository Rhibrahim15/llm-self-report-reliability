# Model Selection Framework v0.1

**Status:** Provisional candidate shortlist; no models selected or frozen.  
**Date:** 8 December 2026  
**Study scope:** English-language first-person self-report generation under controlled prompts and context.

## 1. Purpose

This document defines how candidate instruction-tuned open-weight language models will be selected for the feasibility pilot and, later, the confirmatory study.

The project will compare a small purposive set of exact model configurations. It will not claim that this set represents all language models or supports population-level generalisation to model families.

## 2. Hardware and execution constraint

The researcher's previously reported local machine has an Intel Core i5-4210U CPU, 8 GB RAM, and no usable AI GPU. Local execution of multiple contemporary instruction-tuned models is therefore not the default plan.

The preferred execution strategy is hosted GPU inference with a reproducible interface. A dedicated hosted endpoint is attractive because the model repository revision can be pinned to a specific commit. Hugging Face Inference Endpoints documentation explicitly supports deploying from a specific model repository commit revision:
- https://huggingface.co/docs/inference-endpoints/guides/advanced
- https://huggingface.co/docs/inference-endpoints/guides/update_endpoint

A managed endpoint may incur charges. No provider, paid plan, or free compute entitlement is assumed by this document.

## 3. Candidate shortlist for review

The following are candidates, not final selections:

| Candidate ID | Exact model repository | Family / size | Relevant characteristics | Constraints to check |
|---|---|---|---|---|
| MODEL-CAND-01 | `Qwen/Qwen3-4B-Instruct-2507` | Qwen3, 4B | Instruction-tuned; model card identifies Apache-2.0 licensing; offers a non-thinking instruction variant. | Confirm a stable commit revision, hosted inference availability, parameter support, and endpoint cost. |
| MODEL-CAND-02 | `google/gemma-3-4b-it` | Gemma 3, 4B | Instruction-tuned 4B model; provides a second model family at a similar nominal parameter scale. | Review Gemma terms, confirm the exact text model repository and revision, hosted inference compatibility, and parameter support. |
| MODEL-CAND-03 | `meta-llama/Llama-3.1-8B-Instruct` | Llama 3.1, 8B | Instruction-tuned 8B model from a third model family; useful as a larger comparison point. | Hugging Face access is gated and requires accepting Meta's Llama 3.1 Community License; confirm access, licence conditions, endpoint compatibility, and cost. |

Official model pages:
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Gemma 3 4B instruction-tuned model: https://huggingface.co/google/gemma-3-4b-it
- Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct

The shortlist deliberately spans three model families while keeping the nominal model sizes relatively modest. Parameter count alone does not make the models equivalent. The models differ in training data, alignment, architecture, release date, tokenizer, and licensing. These differences are part of the fixed model comparisons and must be acknowledged.

## 4. Selection criteria

A candidate can be selected only if all essential criteria are met:

1. **Exact identity:** a stable repository identifier and immutable commit/revision can be recorded.
2. **Instruction tuning:** use the documented instruction-tuned/chat variant, not a base checkpoint.
3. **Text-only experimental input:** the target prompts and context are text. Avoid introducing image/audio input pathways.
4. **Reproducible serving:** the inference interface permits recording model revision, prompt messages, generation settings, timestamp, and raw output.
5. **Parameter control:** temperature, top-p (where supported), output limit, and other relevant settings are exposed and logged. Unsupported parameters must be explicitly recorded.
6. **Context fidelity:** the serving interface can submit the fixed contextual transcript with the correct role sequence.
7. **Licensing and access:** terms permit the intended research use and any planned sharing of outputs or metadata.
8. **Feasibility:** the model can be run within the available compute budget and study timeline.
9. **Version stability:** the model and serving configuration can remain unchanged throughout a collection block, or changes can be tracked as separate configurations.

Do not select models because they produce a preferred distribution of self-report answers. Model screening must be based on operational feasibility and prespecified criteria, not on outcome patterns.

## 5. Hosting strategy

### Preferred architecture: pinned hosted inference

Use a hosted endpoint that allows the exact model repository commit to be specified. Record:
- Provider and endpoint identifier (do not publish secrets).
- Model repository and immutable commit hash.
- Endpoint region and hardware/instance type.
- Serving engine and version.
- Tokenizer and chat-template revision where separately versioned.
- Request parameters and defaults.
- Any provider-side transformations or limitations.
- Start/end timestamps and any endpoint changes.

A moving alias such as `main`, `latest`, or an unpinned provider model name is not sufficient for confirmatory reproducibility.

### Alternative architecture: controlled notebook inference

A hosted GPU notebook can be considered if a dedicated endpoint is unaffordable or unavailable. In that case:
- Download from an immutable model commit.
- Pin Python packages, inference libraries, and notebook environment.
- Record accelerator type, quantisation, precision, and serving settings.
- Preserve the exact model files' revision metadata.
- Run the collection in logged batches and preserve failure/restart records.

Notebook sessions may be interrupted and hardware may vary. Those limitations must be documented; do not assume free notebook capacity is guaranteed.

## 6. Generation settings policy

The pilot should test the serving interface and determine which generation parameters are consistently supported across all selected models.

For the confirmatory study:
- Use one prespecified common parameter configuration where technically meaningful.
- If a parameter has different semantics or is unsupported for one model, document the difference rather than silently substituting a value.
- Record the effective request payload and provider-reported settings where available.
- Do not change parameters mid-study to obtain more desirable or consistent answers.
- Use a fixed output-token ceiling sufficient for a concise explanation; determine the exact value during the feasibility pilot and freeze it before confirmatory collection.
- Treat a seed as metadata, not a guarantee of deterministic outputs.

The final temperature, top-p, maximum output tokens, and seed policy remain open decisions.

## 7. Pilot versus confirmatory model decisions

The feasibility pilot may test:
- Whether each candidate can be accessed and queried reliably.
- Whether the full context transcript can be supplied faithfully.
- Whether outputs and metadata can be captured.
- Whether model revisions and serving configurations remain stable.
- Whether request limits, latency, and cost are manageable.

Do not use pilot self-report category distributions to choose the models that make the confirmatory results look strongest. If model selection changes after the pilot, record the operational reason and freeze the final model set before confirmatory collection.

Any model revision or endpoint configuration change during confirmatory collection must be logged. A materially different model revision or serving configuration is a separate model configuration, not a silent continuation.

## 8. Decisions still required

1. Confirm which candidate models can be accessed under their licence terms.
2. Decide whether the project must use zero-cost compute only or can support a small inference budget.
3. Choose a hosting approach that permits immutable revision pinning and faithful context messages.
4. Resolve exact model commit hashes after the hosting approach is tested.
5. Freeze the final model set and generation settings before confirmatory collection.

## 9. Current status

Three candidate models have been identified for feasibility review. None is selected or frozen. No pilot or confirmatory model outputs have been collected under this framework.

**Next action:** establish the available compute budget and verify access to the candidate models and a reproducible inference route. Then create the experiment runner and metadata schema before running any pilot trials.
