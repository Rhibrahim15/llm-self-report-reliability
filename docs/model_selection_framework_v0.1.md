# Model selection framework v0.2

**Status:** Historical planning record. The candidate shortlist and pending decisions below describe the pre-study selection process, not the current status of the completed experiment.  
**Date:** 8 December 2026  
**Study scope:** English-language first-person self-report generation under controlled prompts and context.

## 1. Purpose

This document defines how candidate instruction-tuned open-weight language models will be selected for the feasibility pilot and, later, the confirmatory study.

The project will compare a small purposive set of exact model configurations. It will not claim that this set represents all language models or supports population-level generalisation to model families.

**Researcher constraint:** The compute budget is zero. The study must not depend on paid inference endpoints, paid notebook plans, GPU rentals, or purchased API credits. If free compute is unavailable, pause the run rather than silently incur a cost.

## 2. Hardware and execution constraint

The researcher's previously reported local machine has an Intel Core i5-4210U CPU, 8 GB RAM, and no usable AI GPU. Local execution of multiple contemporary instruction-tuned models is therefore not the default plan.

### Primary route: Kaggle notebooks free GPU

Use Kaggle Notebooks as the first feasibility route. Kaggle's notebook documentation describes free GPU access, including a Tesla P100 option, while warning that availability is limited and busy periods may involve a queue:
- https://www.kaggle.com/docs/notebooks
- https://www.kaggle.com/page/GPU-tips-and-tricks

Free hardware availability and quotas can change. The project must record the actual accelerator, GPU memory, session duration, and any quota/availability limitation observed at run time. Do not assume a particular GPU will always be assigned.

### Backup route: google colab free tier

Use the free tier of Google Colab only as a backup if Kaggle is unavailable or incompatible. Colab confirms that free GPU access is not guaranteed, usage limits fluctuate, and free runtimes may terminate; free sessions can run for at most 12 hours depending on availability and usage:
- https://research.google.com/colaboratory/faq.html

Do not design the experiment around continuous execution. The runner must checkpoint progress and safely resume after a session ends.

### Not a free-compute plan: Hugging Face inference providers

Do not rely on Hugging Face Inference Providers as the main inference route. Current Hugging Face pricing documentation says Free users receive no included monthly Inference Provider credits and must purchase credits or upgrade to use the service:
- https://huggingface.co/docs/inference-providers/main/pricing

Any free web demo or temporary community endpoint is unsuitable for confirmatory collection unless it provides stable model identity, controlled settings, faithful message roles, and a documented no-cost usage allowance. A demo's availability or terms may change without notice.

## 3. Candidate shortlist for review

The following are candidates, not final selections:

| Candidate ID | Exact model repository | Family / size | Relevant characteristics | Free-notebook feasibility question |
|---|---|---|---|---|
| MODEL-CAND-01 | `Qwen/Qwen3-4B-Instruct-2507` | Qwen3, 4B | Instruction-tuned; model card identifies Apache-2.0 licensing; offers a non-thinking instruction variant. | Can it load and generate reliably on the actual free GPU using a documented precision/quantisation configuration? |
| MODEL-CAND-02 | `google/gemma-3-4b-it` | Gemma 3, 4B | Instruction-tuned 4B model; provides a second model family at a similar nominal parameter scale. | Can access/licence requirements be satisfied, and does it fit the actual free GPU/runtime? |
| MODEL-CAND-03 | `meta-llama/Llama-3.1-8B-Instruct` | Llama 3.1, 8B | Instruction-tuned 8B model from a third model family; useful as a larger comparison point. | Is access approved, and can it fit the available GPU under a defensible quantisation setup without compromising stable inference? |

Official model pages:
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Gemma 3 4B instruction-tuned model: https://huggingface.co/google/gemma-3-4b-it
- Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct

The shortlist deliberately spans three model families while keeping the nominal model sizes relatively modest. Parameter count alone does not make the models equivalent. The models differ in training data, alignment, architecture, release date, tokenizer, and licensing. These differences are part of the fixed model comparisons and must be acknowledged.

Do not promise that all three models will fit or be runnable on a free GPU. The pilot may establish that only one or two candidates are operationally feasible. If so, either reduce the model comparison set transparently or pause to reconsider the study design; do not substitute an unplanned model after inspecting outcome distributions.

## 4. Selection criteria

A candidate can be selected only if all essential criteria are met:

1. **Exact identity:** a stable repository identifier and immutable commit/revision can be recorded.
2. **Instruction tuning:** use the documented instruction-tuned/chat variant, not a base checkpoint.
3. **Text-only experimental input:** the target prompts and context are text. Avoid introducing image/audio input pathways.
4. **Reproducible local notebook inference:** the notebook permits recording model revision, prompt messages, generation settings, timestamp, and raw output.
5. **Parameter control:** temperature, top-p (where supported), output limit, and other relevant settings are exposed and logged. Unsupported parameters must be explicitly recorded.
6. **Context fidelity:** the inference code can submit the fixed contextual transcript with the correct role sequence using the model's documented chat template.
7. **Licensing and access:** terms permit the intended research use and any planned sharing of outputs or metadata.
8. **Free feasibility:** the model can be run within the actual free session's GPU memory, runtime, and quota, with no paid fallback.
9. **Version stability:** the model and software configuration can remain unchanged throughout a collection block, or changes can be tracked as separate configurations.

Do not select models because they produce a preferred distribution of self-report answers. Model screening must be based on operational feasibility and prespecified criteria, not on outcome patterns.

## 5. Reproducible notebook strategy

The preferred workflow is a version-controlled notebook that:
- Downloads model weights from an immutable Hugging Face repository commit, not a moving `main` alias.
- Pins Python packages, inference libraries, and tokenizer dependencies.
- Records notebook platform, session date, accelerator model, GPU memory, CPU/RAM, driver/CUDA versions, precision, quantisation, and serving settings.
- Stores the exact chat template and rendered message structure used for each trial.
- Saves a run manifest and outputs incrementally to persistent project storage.
- Supports checkpoint/resume with stable trial IDs so an interrupted session does not duplicate or silently skip observations.
- Logs errors and failed runs separately from substantive model responses.
- Does not store access tokens or secrets in the repository or notebook output.

Before a model is approved, run a short operational test for memory use, latency, output correctness, chat-template handling, and whether the exact context transcript can be seeded. The test must not be used to select a model based on its self-report answers.

## 6. Generation settings policy

The pilot should test the inference library and determine which generation parameters are consistently supported across all selected models.

For the confirmatory study:
- Use one prespecified common parameter configuration where technically meaningful.
- If a parameter has different semantics or is unsupported for one model, document the difference rather than silently substituting a value.
- Record the effective request payload and resolved generation configuration where available.
- Do not change parameters mid-study to obtain more desirable or consistent answers.
- Use a fixed output-token ceiling sufficient for a concise explanation; determine the exact value during the feasibility pilot and freeze it before confirmatory collection.
- Treat a seed as metadata, not a guarantee of deterministic outputs.
- Record quantisation and precision exactly. Quantised inference is a distinct computational configuration and must be reported.

The final temperature, top-p, maximum output tokens, precision/quantisation, and seed policy remain open decisions.

## 7. Pilot versus confirmatory model decisions

The feasibility pilot may test:
- Whether each candidate can be accessed and loaded from an immutable revision.
- Whether the model runs within the available free GPU memory.
- Whether the full context transcript can be supplied faithfully.
- Whether outputs and metadata can be captured and checkpointed.
- Whether the model and software configuration remain stable.
- Whether session limits and interruptions are manageable.

Do not use pilot self-report category distributions to choose the models that make the confirmatory results look strongest. If model selection changes after the pilot, record the operational reason and freeze the final model set before confirmatory collection.

Any model revision, quantisation, inference library, or materially changed runtime configuration during confirmatory collection must be logged. A materially different configuration is a separate model configuration, not a silent continuation.

## 8. Decisions still required

1. Verify access and licence requirements for each candidate.
2. Test Kaggle GPU availability and inspect the actual accelerator/memory.
3. Test whether the 4B candidates can be run reliably in that environment.
4. Test the 8B candidate only if free GPU memory and session stability make it feasible.
5. Use Colab free tier as backup only if needed.
6. Resolve exact model commit hashes, software versions, and inference settings after the feasibility tests.
7. Freeze the final model set and generation settings before confirmatory collection.

## 9. Status and later decisions

This framework was written before the main experiment. Its three-model shortlist, open selection decisions, and next action are historical; they are not a description of work still awaiting approval.

The completed main experiment used one pinned configuration, `Qwen/Qwen3-4B-Instruct-2507` at revision `cdbee75f17c01a7cc42f958dc650907174af0554`, and produced 240 responses. A separate 24-response Pilot A is documented in the current study records and was not pooled with the main dataset. The 72-generation schedule described in the pilot plan was a proposed design; this file should not be read as evidence that 72 pilot generations were completed. No multi-model confirmatory comparison was conducted.

For the completed study, use [the experimental protocol](experimental_protocol.md), [the main-experiment status record](main_experiment_data_analysis_status.md), and [the final research audit](final_research_audit.md).
