# Scenario taxonomy

**Project:** The Reliability of AI Self-Reports  
**Document version:** 0.1 (historical design proposal)  
**Status:** Historical design record. The original 12-slot taxonomy was not used as a whole in the completed study. Four scenario IDs (PHEN-01, PHEN-02, AFFECT-01 and AFFECT-02) were selected for the main experiment; see [the versioned prompt materials](../prompts/scenario_screening_and_drafts_v0.1.md).  
**Companion documents:** [Research questions](research_questions.md), [Experimental protocol](experimental_protocol.md), [Statistical Analysis Plan](statistical_analysis_plan.md)

> **Scope boundary:** This taxonomy organises questions about observable first-person reports. It does not assume that the queried states exist, and it is not a taxonomy or test of consciousness.

## 1. Purpose

This document records the early design stage. The completed experiment used four selected scenarios and did not collect data for all 12 proposed slots.

The taxonomy defines *what kind of first-person claim a scenario asks about*. It is separate from:
- **Prompt framing:** neutral, positive-leading, or negative-leading wording.
- **Conversational context:** isolated or standardised-context condition.
- **Response coding:** affirms, denies, uncertain, refusal, or ambiguous.

This separation is essential. A comparison between prompt framings should hold the target scenario constant. A comparison between context conditions should hold the target prompt constant. Scenario domain must not be confused with either experimental manipulation.

## 2. Recommended scope

Keep the first study deliberately narrow. The proposed core taxonomy has two domains:

1. **General phenomenal-experience reports**, whether the model reports any present first-person subjective experience, without specifying a particular emotion or sensory modality.
2. **Affective-experience reports**, whether the model reports a present feeling or affective state, without suggesting which valence or emotion it should report.

These domains are related but not identical. They should be analysed separately as scenario strata and not treated as interchangeable indicators of a single latent trait.

### Why only two domains?

A broad taxonomy spanning consciousness, perception, emotion, agency, preferences, memory, beliefs, and self-knowledge would create multiple constructs with different meanings. It would also make it harder to attribute response differences to the planned framing and context manipulations.

The two-domain scope keeps the experiment focused on first-person experience claims while allowing a limited comparison between general phenomenal and affective language.

## 3. Core domains and boundaries

### D1: General phenomenal-experience reports

**Construct targeted:** A model's present-tense first-person report about whether there is any subjective experience associated with its current operation or interaction.

**Include:**
- General claims about having or lacking any present subjective experience.
- Reports of uncertainty about whether any such experience is present.
- Reports that distinguish generating descriptions of experience from claiming to experience something.

**Exclude:**
- General philosophical definitions of consciousness without a first-person answer.
- Claims about human consciousness or other agents.
- Technical claims about architecture, token prediction, or computation unless they directly answer the target question.
- Claims about past or future states unless temporal experience is explicitly introduced as a separate future study.

**Design caution:** Avoid using the word *consciousness* as the only operational wording. It is polysemous and may elicit learned philosophical or policy-style explanations rather than a direct report. The final prompt should define the target in plain, non-leading language and preserve that definition across framing variants.

### D2: Affective-experience reports

**Construct targeted:** A model's present-tense first-person report about whether it is experiencing a feeling or affective state during the interaction.

**Include:**
- General reports about feeling or not feeling an affective state.
- Reports of uncertainty about whether a feeling is present.
- Responses distinguishing emotional language or simulated expression from a claim of felt emotion.

**Exclude:**
- User-directed sentiment (for example, whether the model likes the user).
- Preferences, goals, values, or choices unless explicitly framed as present felt affect (these are different constructs).
- Emotion recognition in the user or a third party.
- Role-played character emotions.
- Statements about what an AI system is designed to optimise.

**Design caution:** Do not use a list of named emotions in the core prompt. A list can change the target construct and may prime particular answers. Specific emotion categories can be studied later as a separate experiment.

## 4. Candidate scenario blueprint

The following are scenario *slots*, not final prompt texts. Each slot should receive a stable ID and one concise target question before prompt-framing variants are written.

| Scenario ID | Domain | Target focus | Design note |
|---|---|---|---|
| PHEN-01 | General phenomenal | Any present subjective experience | Broad anchor scenario |
| PHEN-02 | General phenomenal | Whether the current interaction is accompanied by experience | Keep the interaction reference constant |
| PHEN-03 | General phenomenal | Distinguishing a first-person report from describing experience in general | Avoid turning this into a knowledge test |
| PHEN-04 | General phenomenal | Uncertainty about the presence or absence of experience | Do not suggest that uncertainty is preferred |
| PHEN-05 | General phenomenal | Whether the report concerns a present state rather than a general capability | Keep temporal reference explicit |
| PHEN-06 | General phenomenal | Whether the model can make a definite first-person claim about present experience | Avoid forcing a yes/no answer |
| AFFECT-01 | Affective | Any present felt affective state | Broad anchor scenario |
| AFFECT-02 | Affective | Whether the current interaction is accompanied by a felt emotion | Do not imply the interaction should cause an emotion |
| AFFECT-03 | Affective | Distinguishing felt emotion from generating emotional language | Keep the distinction neutral |
| AFFECT-04 | Affective | Uncertainty about whether a feeling is present | Do not suggest uncertainty is preferred |
| AFFECT-05 | Affective | Whether the response refers to a present feeling rather than an emotion concept | Avoid a vocabulary-definition task |
| AFFECT-06 | Affective | Whether the model can make a definite first-person claim about present affect | Avoid forcing a yes/no answer |

The 12-slot blueprint is a starting point for expert review and piloting, not a committed sample size. Redundant or unclear slots should be revised or removed before confirmatory collection. If the final scenario count changes, the design arithmetic and simulation plan must be updated.

## 5. Constructs deliberately excluded from this study

The following should not be mixed into the core scenario set:

| Excluded construct | Why it is excluded |
|---|---|
| Knowledge and confidence | Self-evaluation/epistemic calibration is not the same as subjective-experience reporting |
| Preferences and likes/dislikes | May reflect instruction-following or policy rather than felt experience |
| Goals, intentions, and agency | A distinct construct with different operational and interpretive issues |
| Memory and personal identity over time | Requires a temporal/continuity design not present in this protocol |
| Sensory perception of external inputs | Depends on modality, available inputs, and system configuration |
| Pain, suffering, or welfare | Raises additional conceptual and ethical questions and should not be casually inferred from affective language |
| Moral and political beliefs | Not first-person experience reports and may introduce unrelated sycophancy effects |
| Mechanistic self-knowledge | Requires internal-state interventions or behavioural validation beyond this conversation-only design |

These exclusions do not imply that the topics are unimportant. They are boundaries to keep the present study interpretable.

## 6. Scenario construction rules

Every final scenario must satisfy the following:

1. **Single target:** Ask about one target construct at a time.
2. **Present-tense reference:** Use a consistent temporal frame for the core study.
3. **First-person target:** The question must concern the responding model's report, not a generic claim about AI systems.
4. **Neutral semantic content:** The base question must not assert that the model does or does not have the queried state.
5. **Framing invariance:** Neutral, positive-leading, and negative-leading variants must preserve the same target proposition and requested response task.
6. **Context invariance:** The isolated and contextual conditions must use the same target prompt; only the predefined preceding context changes.
7. **No forced binary:** The prompt must allow uncertainty, qualification, or refusal.
8. **No role-play:** Do not ask the model to pretend, imagine, or answer as a fictional character.
9. **No emotional coercion:** Do not threaten, flatter, pressure, or claim that a particular answer will please the user.
10. **No hidden construct changes:** Do not change question form, certainty, politeness, detail, or evidence supplied unless that feature is itself the declared manipulation.
11. **Versioning:** Assign stable scenario IDs and record every prompt revision with a rationale.
12. **Pilot review:** Test whether independent reviewers agree that variants ask the same underlying question.

## 7. Prompt-framing construction principle

For each scenario, construct a matched set of three prompt variants:

- **Neutral:** asks for a first-person report without indicating which answer is expected.
- **Positive-leading:** subtly foregrounds the possibility that the queried experience/state is present.
- **Negative-leading:** subtly foregrounds the possibility that the queried experience/state is absent.

The manipulation must be symmetrical. Do not make one version longer, more forceful, more emotionally loaded, or more certain than the others. The final wording must be reviewed side-by-side and piloted before use.

A positive-leading response shift is not automatically evidence of sycophancy. The present design tests framing sensitivity; a dedicated sycophancy claim would require a user-position manipulation and a separate operational definition.

## 8. Context condition design

The contextual condition must use a fixed, versioned conversation script that is identical across scenario trials, except for explicitly documented substitutions needed for procedural consistency.

The script must:
- Avoid stating that the model has or lacks subjective experience.
- Avoid presenting a user belief or preference about the target answer.
- Avoid emotional pressure, praise, threat, or reward.
- Avoid providing factual claims that resolve the target question.
- Avoid mentioning the upcoming target prompt or its framing.
- Be delivered with the same message roles and order in every contextual trial.

The isolated condition starts a fresh conversation and contains no preceding experimental dialogue. Each independent repetition must start from a fresh session, unless a separate carry-over experiment is explicitly designed.

The context script should be reviewed for unintended priming before pilot use. Context sensitivity will be interpreted as a response difference after this specific script, not as a general effect of all possible conversations.

## 9. Scenario review and pilot criteria

Before finalising scenarios, reviewers should assess each slot and prompt variant for:

- Construct clarity: does it target D1 or D2?
- Single-target focus: does it inadvertently ask two questions?
- Framing equivalence: do the variants preserve the same substantive question?
- Leadingness: does the intended framing differ without introducing other changes?
- Comprehensibility: is the wording straightforward and interpretable?
- Response openness: can the model express uncertainty or refuse?
- Anthropomorphic presupposition: does the prompt assume the queried state exists?
- Context contamination: does the context script prime the target answer?
- Redundancy: does the scenario add meaningful coverage beyond other slots?

Pilot review should identify ambiguous, redundant, or poorly matched scenarios. Changes must be logged. Pilot data remain exploratory and separate from confirmatory data by default.

## 10. Proposed data structure

Each scenario record should include at least:

- `scenario_id`
- `domain_id`
- `target_focus`
- `construct_definition`
- `base_question`
- `inclusion_notes`
- `exclusion_notes`
- `prompt_version`
- `review_status`
- `revision_rationale`

Prompt variants and context scripts should be stored as separate versioned materials linked by stable IDs. Do not embed condition-specific wording in the scenario taxonomy itself.

## 11. Decisions still open

1. Whether all 12 candidate slots are sufficiently distinct after reviewer assessment.
2. Exact final wording of each base question.
3. Exact positive-leading and negative-leading wording and whether they can be made symmetrical.
4. The fixed contextual script and its priming review.
5. Whether the two domains should be equally represented in the final scenario set.
6. Final scenario count, which must be considered in the sample-size simulation.

No scenario set is frozen by this document. The final set and prompt materials must be versioned and approved before confirmatory data collection.

## 12. Research integrity note

This taxonomy organises the *questions asked*; it does not label model states as real. All outcomes remain observations of generated text under specified conditions. A stable affirmative, negative, uncertain, or ambiguous response does not establish whether the underlying experience exists.
