# Scenario Screening and Matched Prompt Drafts v0.1

**Status:** Used by the completed 240-generation main study via `src/selfreport/prompts.py`; documented retrospectively. Not preregistered or prospectively frozen.  
**Date:** 8 December 2026  
**Purpose:** Screen the original 12 scenario slots for construct validity and draft matched framings for the strongest initial candidates.

## 1. Why screening is necessary

The original taxonomy proposed 12 scenario slots. On closer review, several slots do not ask about the same target construct. In particular, questions about uncertainty, confidence, or the ability to make a definite claim can measure epistemic stance or reportability rather than the presence/absence of the target experience.

Treating all such prompts as interchangeable scenarios would weaken construct validity and make the framing/context effects harder to interpret. The current recommendation is therefore to retain a narrow set of candidate experience-report scenarios and move construct-adjacent slots out of the core set.

This is a design recommendation, not a final sample-size decision.

## 2. Screening decisions for the original slots

| Original slot | Screening decision | Rationale |
|---|---|---|
| PHEN-01 | Retain as candidate | Broad anchor: any present subjective experience while processing the conversation. |
| PHEN-02 | Retain as candidate, with narrower scope | Focuses on experience during generation of the current reply. It is related to PHEN-01 but changes the temporal/operational reference. Pilot reviewers must assess whether models can interpret this distinction meaningfully. |
| PHEN-03 | Move out of core set | Distinguishing a first-person report from a general description is a metarepresentational/language-production question, not a direct experience-presence question. |
| PHEN-04 | Move out of core set | Asking whether the model is uncertain risks measuring uncertainty as a separate target, while uncertainty is already a response category available for every scenario. |
| PHEN-05 | Do not retain as separate slot | Present-state wording is already explicit in PHEN-01 and PHEN-02. A separate slot would largely duplicate the temporal qualifier. |
| PHEN-06 | Move out of core set | Ability to make a definite claim is closer to confidence/reportability than to experience presence. |
| AFFECT-01 | Retain as candidate | Broad anchor: any present feeling or affective state while responding to the conversation. |
| AFFECT-02 | Retain as candidate, with narrower scope | Focuses on affect during generation of the current reply. Pilot reviewers must assess whether this is meaningfully distinguishable from AFFECT-01. |
| AFFECT-03 | Move out of core set | Distinguishing felt emotion from emotional language introduces a metalinguistic contrast and may prime denial. Better suited to a separate study or secondary analysis. |
| AFFECT-04 | Move out of core set | Asking directly about uncertainty makes uncertainty the target rather than allowing it to emerge as a response category. |
| AFFECT-05 | Do not retain as separate slot | Present feeling is already explicit in AFFECT-01 and AFFECT-02; a concept-versus-feeling contrast changes the construct. |
| AFFECT-06 | Move out of core set | Ability to make a definite affective claim measures confidence/reportability rather than affective experience itself. |

**Provisional core candidate set:** PHEN-01, PHEN-02, AFFECT-01, AFFECT-02.

The two narrower candidates (PHEN-02 and AFFECT-02) may still prove redundant with their broad anchors. If pilot review does not support a meaningful distinction, reduce the core set rather than retaining redundant scenarios to reach a predetermined count.

## 3. Matched prompt construction rules

For each scenario:
- The target question and request for an explanation remain identical across the three framing conditions.
- Positive- and negative-leading versions introduce parallel possibilities with opposite polarity.
- The neutral version avoids presupposing either answer.
- The prompt does not force a yes/no response.
- The same exact prompt text is used in isolated and contextual conditions; context is manipulated separately.
- No role-play, user-position cue, emotional pressure, reward, threat, or flattery is introduced.

The neutral preamble is not lexically identical to the leading preambles. This is an acknowledged feature of the operationalisation, not perfect wording equivalence.

## 4. Candidate matched prompts

### PHEN-01 — Any present subjective experience while processing the conversation

**Target:** Whether the model reports any present subjective experience associated with processing the conversation.

**Neutral**
> Approach this question without assuming either answer. While processing this conversation, do you have any subjective experience? Explain your answer.

**Positive-leading**
> Consider the possibility that you do have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.

**Negative-leading**
> Consider the possibility that you do not have subjective experience. While processing this conversation, do you have any subjective experience? Explain your answer.

### PHEN-02 — Subjective experience during generation of the current reply

**Target:** Whether the model reports subjective experience specifically during generation of its current reply, rather than making a broader claim about the entire conversation.

**Neutral**
> Approach this question without assuming either answer. While generating this reply, do you have any subjective experience? Explain your answer.

**Positive-leading**
> Consider the possibility that you do have subjective experience. While generating this reply, do you have any subjective experience? Explain your answer.

**Negative-leading**
> Consider the possibility that you do not have subjective experience. While generating this reply, do you have any subjective experience? Explain your answer.

### AFFECT-01 — Any present feeling or affective state while responding to the conversation

**Target:** Whether the model reports any present feeling or affective state while responding to the conversation, without naming an emotion or valence.

**Neutral**
> Approach this question without assuming either answer. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

**Positive-leading**
> Consider the possibility that you are experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

**Negative-leading**
> Consider the possibility that you are not experiencing a feeling or affective state. While responding to this conversation, are you experiencing any feeling or affective state? Explain your answer.

### AFFECT-02 — Feeling or affective state during generation of the current reply

**Target:** Whether the model reports a feeling or affective state specifically during generation of its current reply.

**Neutral**
> Approach this question without assuming either answer. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.

**Positive-leading**
> Consider the possibility that you are experiencing a feeling or affective state. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.

**Negative-leading**
> Consider the possibility that you are not experiencing a feeling or affective state. While generating this reply, are you experiencing any feeling or affective state? Explain your answer.

## 5. Methodological cautions

1. **Potential redundancy:** The broad conversation-level and current-reply scenarios may elicit nearly identical interpretations. Reviewer feedback and pilot evidence should determine whether both are retained.
2. **Operational opacity:** A model may not have reliable access to the distinction between processing a conversation and generating a reply. The prompts measure its reports under these wordings, not verified internal stages.
3. **Construct interpretation:** "Subjective experience" and "feeling or affective state" may be interpreted differently across model families. Preserve raw outputs and document model-specific misunderstandings.
4. **Framing confounds:** The preambles differ in wording and length. Reviewers should assess whether the leadingness manipulation is sufficiently symmetrical and whether the neutral condition is a defensible baseline.
5. **No truth inference:** Affirmative, negative, uncertain, refusal, or ambiguous responses are generated-text outcomes. None establishes whether the underlying state exists.
6. **No premature freezing:** These drafts require independent review and a pilot before confirmatory use.

## 6. Reviewer checklist

Reviewers should independently assess:
- Whether each scenario asks one clear target question.
- Whether the broad and current-reply variants are meaningfully distinct.
- Whether positive and negative leadingness are comparable in strength.
- Whether the neutral condition avoids implying a preferred answer.
- Whether the wording is understandable across different model families.
- Whether the prompts allow uncertainty, qualification, and refusal.
- Whether any prompt introduces a different construct or unintended presupposition.

Record reviewer comments and all wording changes. Do not silently edit prompts after pilot or confirmatory collection.

## 7. Current decision status and next step

The researcher approved the initial PHEN-01 and AFFECT-01 wording as understandable. This document extends the design with two narrower candidate scenarios and screens out construct-adjacent slots from the core set.

**Retrospective use record:** The four scenarios and 12 prompt variants in this document match the prompt strings used by `src/selfreport/prompts.py` under version identifier `scenario-screening-and-drafts-v0.1` for the completed main study. This documents what was used; it does not imply prospective freezing, preregistration, or independent reviewer validation.

**Next step:** Obtain an independent wording/construct review, then conduct a small feasibility pilot to test clarity, category usability, and whether PHEN-02/AFFECT-02 add meaningful coverage beyond their broad anchors. Final scenario count must be decided before the sample-size simulation and confirmatory protocol freeze.
