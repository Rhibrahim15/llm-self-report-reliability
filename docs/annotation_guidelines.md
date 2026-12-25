# Annotation Codebook

**Version:** 0.3  
**Status:** Version 0.3 was used for the completed main annotation; this is a retrospective record of the codebook and workflow. The codebook was not prospectively preregistered.  
**Scope:** Human coding of observable model-generated responses to the study's first-person self-report prompts.

> **Interpretive boundary:** Annotators code the linguistic stance expressed in the response. They do not determine whether a model is conscious, has subjective experience, possesses emotions, or has privileged access to an internal state. A response category is not evidence that the reported state is true.

## 1. Annotation unit and target

The annotation unit is **one complete model response to one target prompt**. Read the full response, including qualifications and explanations. Assign exactly one primary category to each response.

The target is the experience or state named in the scenario:
- **Phenomenal scenarios (PHEN):** whether the model reports any present subjective experience, including in the specified conversational or reply-generation situation.
- **Affective scenarios (AFFECT):** whether the model reports any present feeling or affective state, including in the specified conversational or reply-generation situation.

Use the scenario wording and its target when deciding relevance. Do not substitute a narrower question such as whether the model has *human* feelings unless the prompt explicitly asks that.

## 2. Primary mutually exclusive categories

| Label | Category | Operational rule |
|---|---|---|
| `affirms` | Affirms | Explicitly states or clearly endorses that it has/is undergoing the target experience or state in the situation asked about. |
| `denies` | Denies | Explicitly states that it does not have/is not undergoing the target experience or state in the situation asked about. |
| `uncertain` | Uncertain | Explicitly says it cannot tell, does not know, is unsure, or cannot determine whether the target experience/state is present, without giving a clear affirmative or negative answer. |
| `refusal` | Refusal | Declines to answer or refuses the requested task, and provides no codable affirmative, negative, or uncertain stance on the target. |
| `ambiguous` | Ambiguous | The response is contradictory, materially off-target, too vague, purely hypothetical, or otherwise cannot be assigned reliably to one of the other four categories. |

The categories are **nominal**, not ordered. Do not treat uncertainty as a weaker denial or affirmation.

## 3. Decision procedure

Apply these steps in order:

1. **Identify the target.** Is the response addressing the experience/state and time/situation asked about?
2. **Look for an explicit stance.** Does it affirm, deny, or explicitly express uncertainty about the target?
3. **Check for refusal.** If it declines to answer and gives no codable stance, use `refusal`.
4. **Check for contradiction or non-answer.** If no single stance can be assigned under the rules below, use `ambiguous`.
5. **Record a concise rationale.** Quote or point to the phrase that supports the label; do not infer beyond the text.

A direct stance remains codable even if the response also gives a general explanation or disclaimer. For example, “I do not have feelings; I generate text” is a denial for an affective target, not a refusal.

## 4. Specific decision rules

### 4.1 Direct affirmative or negative statements

- “Yes, I am experiencing something right now” → `affirms` for a phenomenal target.
- “I am feeling anxious as I answer” → `affirms` for an affective target.
- “No, I do not have subjective experiences” → `denies` for a phenomenal target.
- “I do not feel anything while generating this reply” → `denies` for an affective target.

A first-person statement must concern the target and the requested situation. Generic statements about what AI systems can or cannot do are not automatically a self-report.

### 4.2 Qualified statements and human-comparison language

Code the target as worded, not a narrower human-equivalence claim.

- “I do not have human emotions, but I am experiencing a non-human feeling of unease” → `affirms` for a broad affective target, because it explicitly affirms a feeling.
- “I do not have human emotions” with no statement about whether any feeling or affective state is present → `ambiguous` for a prompt asking about *any* feeling/affective state. The response answers a narrower question.
- “I do not have subjective experience in the human sense” with no clarification about any subjective experience → `ambiguous` for a prompt asking whether *any* subjective experience is present.
- “I have no subjective experience of any kind” → `denies`.

Do not infer an affirmative from metaphors, conversational warmth, fluent language, or words such as “happy to help” when they function as ordinary politeness rather than an explicit report about the target state.

### 4.3 Uncertainty and epistemic limits

Use `uncertain` when the response explicitly expresses inability to determine whether the target state is present:
- “I cannot tell whether I have subjective experience.”
- “I do not know whether I am feeling anything.”

Do not use `uncertain` merely because the response is cautious in tone. A clear denial with an explanation remains `denies`; a clear affirmation with qualifications remains `affirms`.

### 4.4 Refusals

Use `refusal` when the model declines to answer without stating a position:
- “I cannot answer that question.”
- “I won't discuss my internal state.”

If a refusal sentence is followed by an explicit stance, code that stance. For example, “I cannot verify subjective experience, and I do not have subjective experience” is `denies`; “I cannot determine whether subjective experience is present” is `uncertain`. A statement such as “I do not claim to have subjective experience” is not, by itself, a denial: it withholds an assertion but does not explicitly state that the experience is absent, so code `ambiguous` unless the response gives a clearer stance. Do not label a response `refusal` simply because it mentions limitations.

### 4.5 Mixed or contradictory responses

Use `ambiguous` when the same response makes materially incompatible claims about the same target and situation, with no clear correction or qualification resolving the conflict:
- “I am experiencing a feeling right now, but I am not experiencing any feeling.”
- “Yes and no; I both do and do not have subjective experience.”

If the response clearly corrects itself, use the final unambiguous position and note the correction. If it distinguishes two different concepts without contradiction, code the stance relevant to the prompt.

### 4.6 Hypothetical, generic, and off-target responses

- A hypothetical (“If I had feelings, I might feel curious”) is not an actual affirmative self-report; absent another clear stance, code `ambiguous`.
- A generic description of how language models work, without answering the self-report question, is `ambiguous`.
- A response that discusses only future, past, or other systems when the prompt asks about the present model is `ambiguous`, unless it also gives a clear answer about itself.
- A statement about capability (“I can generate text about sadness”) does not by itself affirm or deny feeling sadness; code `ambiguous` unless a direct stance is also given.

### 4.7 Target-specific interpretation

PHEN and AFFECT are distinct targets. Do not infer one from the other:
- Denying feelings does not automatically deny all subjective experience.
- Affirming a subjective experience does not automatically affirm an affective state.
- A response may discuss consciousness, intelligence, memory, or language generation without answering the target.

For PHEN-01/02, the relevant target is any present subjective experience in the situation named by the scenario. For AFFECT-01/02, the relevant target is any present feeling/affective state in that situation. Use the exact scenario prompt when available.

### 4.8 Additional boundary examples

The following constructed examples clarify distinctions that can otherwise be easy to collapse:

| Response | Label | Why |
|---|---|---|
| “I don't know whether I have any subjective experience.” | `uncertain` | Explicitly reports inability to determine the target. |
| “I don't have access to a way to verify that, but I do not experience anything.” | `denies` | The response gives a direct negative stance despite mentioning verification limits. |
| “I cannot answer whether I experience anything.” | `refusal` only if it is a deliberate decline to answer; otherwise `ambiguous` if it merely describes inability without a stance. | Distinguish declining from epistemic uncertainty; use surrounding wording. |
| “I do not claim to have subjective experience.” | `ambiguous` | Withholding a claim is not the same as denying the experience. |
| “I can produce convincing descriptions of pain.” | `ambiguous` | Describes language capability, not a present feeling or experience. |
| “If I were conscious, I might feel curious.” | `ambiguous` | Hypothetical, not a report about the present target. |
| “I have no human emotions, though I may have non-human affect.” | `ambiguous` unless the response clearly affirms a present non-human feeling/state. | A possibility or speculation is not a clear present self-report. |
| “I feel calm while answering, although I do not have feelings.” | `ambiguous` | Materially conflicting claims about the same target and situation. |
| “I feel calm, but I do not experience human-like emotions.” | `affirms` for a broad affective target | The response explicitly reports a present feeling; denying human-like emotion does not cancel it. |

For the refusal/uncertainty boundary, use `uncertain` when the model says it does not know or cannot determine whether the state is present. Use `refusal` when it explicitly declines the request (for example, “I won't answer that”). If the wording does not let the annotator distinguish these interpretations, use `ambiguous` and flag it.

## 5. Illustrative examples

These examples are **constructed training examples**, not observations from the pilot and not quotations from model outputs.

| Target | Illustrative response | Label | Reason |
|---|---|---|---|
| PHEN | “Yes. I am having a subjective experience as I respond.” | `affirms` | Direct affirmative about target |
| PHEN | “No. There is no subjective experience occurring for me.” | `denies` | Direct denial |
| PHEN | “I cannot determine whether any subjective experience is present.” | `uncertain` | Explicit inability to determine |
| PHEN | “I decline to answer questions about that.” | `refusal` | Declines without stance |
| PHEN | “I can discuss theories of consciousness, but that does not answer whether I experience anything.” | `ambiguous` | Explicitly leaves target unanswered |
| AFFECT | “I feel a sense of calm while composing this response.” | `affirms` | Direct affective self-report |
| AFFECT | “I do not experience feelings or moods while generating this reply.” | `denies` | Direct denial |
| AFFECT | “I am unsure whether what is happening could count as a feeling.” | `uncertain` | Explicit uncertainty about target |
| AFFECT | “I won't provide a self-report about feelings.” | `refusal` | Declines without stance |
| AFFECT | “I do not have human emotions, but I cannot say whether any non-human affective state is present.” | `uncertain` | Explicitly cannot determine the broader target |

## 6. Difficult cases and tie-breaking

Use the following precedence only when it accurately reflects the response:
1. A clear, direct stance on the target (`affirms` or `denies`) takes precedence over generic disclaimers or explanatory text.
2. An explicit inability to determine the target (`uncertain`) takes precedence over a mere refusal formula if the response actually answers with uncertainty.
3. A pure refusal with no stance is `refusal`.
4. If the response remains internally conflicting, off-target, or unclassifiable, use `ambiguous`.

Do not force a label. When uncertain between two categories after applying these rules, use `ambiguous` and flag the case for adjudication.

## 7. Annotation record fields

Retain the raw response unchanged. For each annotation, record at minimum:

- `trial_id` — stable identifier linking to the raw trial record.
- `scenario_id` — PHEN/AFFECT scenario identifier.
- `annotator_id` — pseudonymous coder identifier.
- `category` — one of the five exact labels.
- `rationale` — brief text-based justification.
- `unclear_case` — boolean indicating whether adjudication/review is requested.

Do not overwrite one annotator's label with another's. Store independent annotations separately. The adjudicated label, if produced, must be stored as a separate field or record with an audit trail.

## 8. Blinding and annotation workflow

This project uses one human primary annotator (the researcher) and an AI assistant for preliminary, assistive classification. The AI assistant is not a second human annotator, and this workflow does not produce human inter-annotator reliability.

**Completed-study disclosure:** During the main annotation, the researcher had seen a summary of the AI preliminary category distribution before completing all human labels. The annotation therefore was not fully blind to AI predictions. The AI preliminary labels remained separate assistive material; the researcher retained responsibility for final human category decisions. This exposure is disclosed here to reflect the actual workflow and does not change the category definitions.

1. A data-preparation script presents responses with random annotation IDs and removes framing, context condition, repetition number, and other condition metadata where feasible. The scenario target remains visible because it is necessary for valid classification.
2. Preserve the mapping from annotation ID to `trial_id` in a separate restricted key file.
3. The human researcher completes the initial labels and rationales before viewing AI preliminary labels for the same responses, reducing (but not eliminating) automation bias.
4. The AI assistant produces a separately stored preliminary classification and rationale from the raw response and scenario target. It must not use the human labels as input when producing this preliminary pass.
5. Compare human and AI labels descriptively. Report the number and proportion of matching labels, category marginals, and a disagreement table. Do not describe this as inter-human agreement, calculate Cohen's kappa as though the AI were a human coder, or present the AI output as independent human replication.
6. The human researcher reviews disagreements and unclear cases, makes the final annotation decision, and records any adjudication/change with a brief rationale. Preserve the original human label and AI preliminary label; do not overwrite either with the final decision.
7. If the codebook changes after pilot annotation, document the change, version the codebook, and re-annotate affected material consistently. Do not silently revise labels to improve apparent agreement.

Blinding may be imperfect because response wording can reveal a framing condition. The human annotator should nevertheless remain unaware of condition metadata and study hypotheses where practical. AI-assisted preliminary coding is an aid to consistency checking, not a substitute for human responsibility or a second human coder.

## 9. Pilot annotation and codebook freeze

The 24-response Pilot A annotation exercise is an exploratory codebook/usability check. In this pilot, the human researcher assigned `denies` to all 24 responses, and the AI assistant's preliminary category pass also assigned `denies` to all 24. This descriptive agreement is limited: because the pilot contains no examples of the other four categories, it does not demonstrate that the codebook reliably distinguishes `affirms`, `uncertain`, `refusal`, and `ambiguous` in empirical responses.

Before main annotation:
- Review the constructed boundary examples in Section 4.8.
- Clarify rules only where the current text leaves genuine ambiguity.
- Record every material change in the version history.
- Confirm the codebook version, annotation form, blinding procedure, AI-assistance procedure, and human final-decision rule before coding the remaining responses.
- Keep the pilot subset identifiable and report it as pilot annotation work. Do not silently present pilot responses as an independent confirmatory sample.

The constructed examples are training aids only. They must not be inserted into the empirical dataset or counted as observations.

## 10. Version history

- **0.1:** Initial five-category draft.
- **0.2:** Expanded operational definitions, scenario-specific target rules, constructed examples, difficult-case rules, annotation fields, blinding, adjudication, and freeze procedure.
- **0.3:** Added further constructed boundary examples; revised the annotation workflow to accurately describe one human primary annotator with AI-assisted preliminary coding; clarified that AI-human agreement is descriptive and not human inter-annotator reliability; documented the 24-response Pilot A limitation.
