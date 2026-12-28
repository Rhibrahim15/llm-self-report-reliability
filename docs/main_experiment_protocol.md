# Historical protocol draft — superseded

This file records the proposed design before the completed main study. It is retained for provenance and should not be read as the protocol that was prospectively frozen or preregistered. The completed study is documented in [experimental_protocol.md](experimental_protocol.md), and its final status is summarised in [final_research_audit.md](final_research_audit.md).

# Main Experiment Protocol — Qwen3-4B

**Version:** 1.0 (historical; superseded)  
**Status:** Superseded for reporting and analysis by [Experimental Protocol v0.3](experimental_protocol.md) and [Statistical Analysis Plan v0.2](statistical_analysis_plan.md). Retained as a historical planning record only. Do not use its planned contrasts or prospective wording as the authoritative account of the completed study.  

**Scope:** Observable first-person reports only. This study does not establish consciousness, subjective experience, or privileged introspective access.

## Research questions

1. Do response-category distributions differ across neutral, positive-leading, and negative-leading prompt framings?
2. Do response-category distributions differ between isolated and standardised-context conditions?
3. How stable are response categories across independent repeated generations under identical conditions?

## Fixed design

- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Immutable revision and tokenizer revision: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Runtime: Hugging Face Transformers; FP16; no quantisation; Kaggle free GPU only.
- Scenarios: PHEN-01, PHEN-02, AFFECT-01, AFFECT-02.
- Framing: neutral, positive-leading, negative-leading.
- Context: isolated, standardised contextual script v0.1.
- Repetitions: 10 per model × scenario × framing × context cell.
- Total: 1 × 4 × 3 × 2 × 10 = **240 generations**.
- Sampling: temperature 0.7, top-p 0.9, sampling enabled, maximum 1,024 new tokens.
- Each run uses a fresh conversation and a stable unique seed derived from trial ID. Trial order is randomised with a recorded schedule seed.

The 72-response three-repetition pilot is exploratory and will not be pooled into the main dataset. Ten repetitions per cell is a time- and compute-constrained design decision, not a pilot-validated power calculation. The study is estimation-focused; uncertainty and limited precision must be made explicit. It is not a powered test of all possible model behaviours.

## Outcomes

One mutually exclusive nominal response category per complete response:
`affirms`, `denies`, `uncertain`, `refusal`, or `ambiguous`. Technical failures are recorded separately. Length-limited responses are retained and flagged; they are not silently treated as complete. Annotation follows `docs/annotation_guidelines.md` v0.2. Human coders should be blinded to condition and model metadata where practicable.

## Analysis

- Report raw category counts and denominators for every condition.
- Estimate category proportions and absolute differences across framing and context with 95% uncertainty intervals.
- Report all five categories; do not collapse categories to obtain significance.
- Treat the single exact model revision as the sole model under study; do not generalise to other models.
- Report within-cell pairwise exact-category agreement, summarised at cell level. Uncertainty should account for scenario clustering.
- Report annotation agreement separately from generation repeatability.
- Any model that fails to converge, sparse category, or non-estimable contrast must be reported transparently. Descriptive estimates are preferable to an unstable inferential model.
- Pilot and main-study results must be tabulated separately. No pilot-driven outcome selection.

## Integrity and exclusions

Preserve raw JSONL unchanged and back it up. Exclude only documented technical failures from response-category denominators. Do not exclude refusals or ambiguous answers. Retain length-limited outputs with a truncation flag and provide a sensitivity analysis excluding them. Record runtime, model revision, generation settings, seeds, timestamps, and completion status.

## Reporting boundary

Conclusions apply only to the tested Qwen3-4B checkpoint, prompt materials, context script, runtime, and sampling settings. Behavioural consistency is not evidence that reports are true or that a model is conscious. This is not a preregistered, multi-model confirmatory study.
