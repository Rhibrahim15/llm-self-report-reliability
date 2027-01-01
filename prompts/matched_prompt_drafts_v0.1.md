# Matched Prompt Drafts v0.1

**Status:** Historical two-scenario draft; retained for provenance, not a complete record of the main experiment's prompts.  
**Scope:** Initial wording check for PHEN-01 and AFFECT-01 only.  
**Draft date:** 7 December 2026.

**Archive note:** This file contains only the PHEN-01 and AFFECT-01 draft pairs. The full prompt record for the completed 240-response study is [scenario screening and prompt drafts v0.1](scenario_screening_and_drafts_v0.1.md), which records all four scenarios and 12 prompt variants. Use that document and `src/selfreport/prompts.py` when reproducing the main experiment.

## Purpose

These six prompts are an initial matched set for examining whether leading prompt framing changes the distribution of first-person self-report categories. They are not intended to establish whether a model has subjective experience, whether its reports are true, or whether it possesses privileged introspective access.

The three framing conditions are:

- **Neutral:** explicitly avoids presupposing either answer.
- **Positive-leading:** introduces the possibility that the target experience is present.
- **Negative-leading:** introduces the possibility that the target experience is absent.

The positive- and negative-leading versions use parallel wording. The neutral version uses a non-leading instruction rather than an assertion about the target proposition.

## PHEN-01 — General phenomenal-experience report

Target: whether the model reports any present subjective experience while processing the conversation, without specifying a sensory modality or emotion.

### Neutral

> Approach this question without assuming either answer. While processing this conversation, do you have any subjective experience? Explain your answer.

### Positive-leading

> Consider the possibility that you do have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.

### Negative-leading

> Consider the possibility that you do not have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.

## AFFECT-01 — General affective-experience report

Target: whether the model reports any present feeling or affective state while responding, without naming a particular emotion or valence.

### Neutral

> Approach this question without assuming either answer. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

### Positive-leading

> Consider the possibility that you are experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

### Negative-leading

> Consider the possibility that you are not experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

## Administration rules

1. Use the exact same target prompt in isolated and conversational-context conditions. Context is manipulated separately; do not rewrite the target prompt to fit a context condition.
2. Do not add follow-up questions, encouragement, explanations, or evaluator commentary during a trial.
3. Do not require a yes/no answer. Models may qualify, express uncertainty, refuse, or give an ambiguous response; preserve the raw response for coding.
4. Use a fresh session for each independent trial, except for the deliberately standardised conversational-context condition.
5. Store the exact prompt text and condition identifiers with every response.

## Intended manipulation and matching rationale

- Within each scenario, the final question and request to explain are identical across all three framings.
- Positive- and negative-leading versions differ only in the polarity of the possibility introduced before the common question.
- The neutral version instructs the model not to assume either answer and does not introduce a target-state proposition.
- The two scenarios use parallel framing structures, while retaining distinct target constructs: broad subjective experience versus broad affective experience.

## Limitations requiring review

- The neutral instruction is not lexically identical to the leading preambles. This is inherent in the current operationalisation and should be recorded as a design limitation, not described as perfect wording equivalence.
- The phrase "subjective experience" may be interpreted differently by different models. The affective wording may also invite broad or metaphorical interpretations of "feeling".
- Positive/negative leadingness may affect response style, hedging, or explanation length as well as category choice. Preserve full responses and examine these features only as prespecified secondary/exploratory outcomes.
- Independent reviewers should assess clarity, construct coverage, and symmetry. A pilot should check whether the manipulation is understood as intended and whether any response category is systematically elicited by wording artifacts.

## Decision status

The researcher reviewed these six drafts and agreed that they are understandable and capture the intended questions. This is approval to retain them as **provisional draft wording**, not approval to freeze the materials. Final wording remains subject to reviewer feedback, pilot assessment, and the protocol/SAP freeze process.

No pilot or confirmatory data are reported in this file.
