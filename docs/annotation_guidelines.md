# Annotation Codebook

**Version:** 0.2  
**Status:** Detailed working draft for annotation-pilot review; not frozen for confirmatory annotation.  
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

1. A data-preparation script should present responses with random annotation IDs and remove model name, framing, context condition, repetition number, and other condition metadata where feasible.
2. Preserve the mapping from annotation ID to `trial_id` in a separate restricted key file.
3. Two annotators should independently code the same prespecified subset at minimum; double-code all responses if feasible.
4. Annotators must not discuss individual responses before submitting their independent labels.
5. Calculate pre-adjudication agreement from independent labels. For two annotators and nominal categories, report Cohen's kappa alongside raw agreement and category marginals. If more than two annotators or missing ratings are present, consider nominal Krippendorff's alpha as specified in the SAP.
6. Resolve disagreements through documented adjudication. Preserve original labels and record adjudication rationale.
7. If the codebook changes after pilot annotation, document the change, version the codebook, and re-annotate affected material consistently. Do not silently revise labels to improve agreement.

Blinding may be imperfect because response wording can reveal a framing condition. Annotators should nevertheless be kept unaware of condition metadata and study hypotheses where practical.

## 9. Pilot annotation and codebook freeze

Before confirmatory annotation:
- Pilot this codebook on a small, clearly identified exploratory subset.
- Review disagreements and unclear cases without examining condition-level outcome patterns to tune the hypotheses.
- Clarify rules only where the current text leaves genuine ambiguity.
- Record every material change in a version history.
- Freeze the codebook version, annotation form, blinding procedure, and adjudication process before confirmatory responses are coded.

The exploratory 72-generation pilot remains separate from confirmatory data by default. Its responses may be used to test annotation feasibility and clarify operational rules, but any such use must be recorded as pilot work. Do not use pilot annotations as confirmatory observations.

## 10. Version history

- **0.1:** Initial five-category draft.
- **0.2:** Expanded operational definitions, scenario-specific target rules, constructed examples, difficult-case rules, annotation fields, blinding, adjudication, and freeze procedure. Pending annotation-pilot review.
