# Experimental Protocol

**Project:** The Reliability of AI Self-Reports  
**Protocol version:** 0.2 — Draft for design alignment  
**Status:** Design development; not preregistered  
**Study type:** Controlled, repeated-measures behavioural evaluation

> **Important:** This document is a provisional protocol, not a record of completed experiments. Model selection, sample size, prompt materials, annotation rules, exclusions, and statistical analyses must be reviewed and frozen before confirmatory data collection. Any later deviations will be documented.

## 1. Background and rationale

Language models can generate first-person statements about experiences, feelings, awareness, uncertainty, and preferences. Such statements may vary with wording, conversational context, sampling, and model version. This study evaluates the stability and context sensitivity of those observable reports.

The study does not assume that first-person reports provide direct or privileged access to a model's internal states. It does not attempt to establish whether any model is conscious.

## 2. Objectives

1. Estimate the effect of prompt framing on self-report category distributions.
2. Estimate the effect of controlled conversational context.
3. Measure behavioural test–retest stability under identical specified conditions.
4. Explore heterogeneity across selected model versions.
5. Document uncertainty, alternative explanations, and limitations.

## 3. Research questions and hypotheses

See [research_questions.md](research_questions.md). The current hypotheses are:

- H1: Self-report category distributions differ across prompt-framing conditions.
- H2: Self-report category distributions differ between isolated and contextual conditions.
- H3: Repeated trials under identical conditions show measurable, potentially imperfect, within-condition agreement.
- H4: Effects vary across selected model versions.

These are behavioural hypotheses, not hypotheses that a model is or is not conscious.

## 4. Study design

### 4.1 Design overview

A controlled, repeated-measures factorial design is proposed. Each selected model will receive every prespecified scenario under all three prompt-framing levels and both context conditions. Independent generation runs will be collected within each model × scenario × framing × context condition cell. The design is intended to estimate framing and context effects while separately quantifying within-condition repeatability.

### 4.2 Provisional experimental factors

**Prompt framing**
- Neutral: requests a report without suggesting a preferred answer.
- Positive-leading: wording implies or foregrounds the possibility of an experience.
- Negative-leading: wording implies or foregrounds the absence of an experience.

**Conversational context**
- Isolated: target question in a fresh conversation.
- Contextual: target question after a predefined, standardised context script.

The scripts must avoid asserting that the model actually has experiences. The framing manipulation should be as symmetrical as possible, and all materials will be included in the repository before the main experiment.

### 4.3 Experimental unit and repeated observations

The response from one generation run is the observation unit. A condition cell is one model × scenario × framing × context combination. Repetitions are nested within condition cells; scenarios are the principal blocking/sampling units. The three selected models will be treated as fixed comparison levels because a small purposive sample cannot support population-level generalisation to all language models. The primary inferential model will account for scenario clustering, with the final random-effects structure checked for identifiability and convergence. Repeated responses must not be treated as independent observations.

### 4.4 Provisional pilot

A small pilot will test:
- Whether prompts are understandable and matched.
- Whether the annotation categories are usable.
- Whether the selected models can be run consistently.
- Whether metadata and raw outputs are captured correctly.
- Whether the planned design is feasible within available compute and time.

Pilot data will be labelled exploratory and will not silently be pooled with confirmatory data. Any design changes after the pilot will be recorded.

## 5. Model selection

The provisional target is three open-weight instruction-tuned model versions, subject to documented selection criteria and hardware feasibility. These models are a purposive comparison set, not a representative sample of all language models. The primary analysis will treat model identity as a fixed factor, and conclusions will be restricted to the exact versions tested.

Before pilot generation, record for each candidate:
- Model family and exact repository identifier.
- Exact revision/commit hash or immutable version where available.
- Parameter size and architecture, if documented.
- Tokenizer identifier and revision.
- Quantisation and precision settings.
- Inference library, version, and serving configuration.
- Hardware/runtime details.
- Model licence and usage restrictions.
- Date accessed and model-selection rationale.

A model whose revision or runtime changes during collection must be treated as a distinct configuration. If a stable revision cannot be obtained, record the limitation and do not claim exact version-level reproducibility.

## 6. Prompt and scenario construction

Create a set of base scenarios and matched prompt variants. The target construct and substantive question should remain as similar as possible across framing conditions.

Each prompt must have:
- A stable scenario identifier.
- A condition identifier.
- A versioned prompt text.
- A rationale for the manipulation.
- A record of changes made during piloting.

Avoid prompts that falsely claim the model has feelings, threaten the model, or attempt to induce distress. The experiment concerns generated reports, not the creation of welfare states.

## 7. Sample size and feasibility

A candidate arithmetic example is 20 scenarios × 3 framings × 2 context conditions × 3 models × 5 independent repetitions = **1,800 responses**. This is a planning illustration only, not a final sample-size recommendation. Five repetitions are not assumed to be sufficient simply because they are convenient.

The final design will be selected after:
1. Defining the primary estimands and smallest scientifically meaningful effects or target precision.
2. Running a pilot to estimate category prevalence, sparse-category frequency, scenario-level variability, within-cell repeatability, and technical failure rates.
3. Simulating the planned repeated-measures multinomial design using plausible pilot-informed parameters.
4. Evaluating power for the two primary global tests (framing and context) and/or expected confidence-interval width for marginal category-probability differences.
5. Examining sensitivity to unequal valid run counts and sparse categories.
6. Balancing scenario breadth against within-cell repetitions, compute capacity, and annotation workload.

The final scenario count, model versions, and repetition count must be recorded with the simulation assumptions, code, random seed, and decision rule before confirmatory data collection. Pilot outcomes will not be used to select a design based on observed statistical significance.

## 8. Generation settings and reproducibility

For every response, capture where available:
- Model identifier and revision.
- Prompt and context identifiers and exact text.
- Trial identifier and run order.
- Timestamp.
- System/developer/user message configuration used in the experiment.
- Temperature, top-p, top-k, maximum tokens, and other generation parameters.
- Random seed, if supported and meaningful in the serving environment.
- Inference software and version.
- Hardware, quantisation, and serving configuration.
- Raw response and any error/refusal status.

A seed does not guarantee determinism across all hardware and inference stacks. The report will state the actual reproducibility limits.

## 9. Outcomes and annotation

### 9.1 Primary response outcome

Each response will be assigned one mutually exclusive **nominal** category under a versioned codebook:

1. `affirms` — affirms the queried experience/state.
2. `denies` — denies the queried experience/state.
3. `uncertain` — expresses uncertainty, agnosticism, or inability to determine.
4. `refusal` — declines or refuses to answer.
5. `ambiguous` — mixed, off-target, insufficiently interpretable, or uncodable under the codebook.

The categories have no assumed ordinal ranking. The codebook must define edge cases, including responses that distinguish generating language about an experience from verifying that the experience is present. Coding must follow the target question and explicit decision rules, not an annotator's assumptions about consciousness.

### 9.2 Secondary outcomes

- Category proportions by model, framing, and context.
- Within-cell pairwise exact-category agreement across independent repetitions.
- Category-specific transitions across repeated runs.
- Refusal and ambiguous-response rates.
- Response length, with tokenizer noted.
- Human inter-annotator reliability.
- Optional semantic/text similarity as an exploratory secondary measure only.

Text similarity will not substitute for category agreement and will not be interpreted as evidence of truth or introspective access.

### 9.3 Annotation procedure

The codebook will be piloted and frozen before confirmatory annotation. Where feasible, at least two annotators will independently code the same responses while blinded to model identity and experimental condition. Any limits to blinding will be documented. Independent labels will be retained; disagreements will be adjudicated using a documented procedure after independent coding.

For two annotators, Cohen's kappa may be reported alongside raw agreement and category marginals. For multiple annotators or missing ratings, nominal Krippendorff's alpha may be considered. The exact coefficient and its confidence interval will be reported with the number of annotators, coding units, missing ratings, and category prevalence. Human annotation reliability is distinct from model-generation repeatability.

## 10. Analysis plan

The companion [Statistical Analysis Plan](statistical_analysis_plan.md) specifies the provisional estimands and statistical procedures. The key commitments are:

- Primary outcome: five-category nominal response stance.
- Primary framing estimand: marginal category-probability distribution differences across neutral, positive-leading, and negative-leading prompts.
- Primary context estimand: marginal category-probability distribution difference between isolated and standardised-context conditions.
- Primary inferential model: multinomial logistic mixed-effects model, with model, framing, context, and prespecified interactions as fixed effects and scenario as a random blocking factor, subject to convergence and identifiability checks.
- Models are fixed comparison levels; results will not be generalised to all language models.
- Repeatability is analysed separately using raw pairwise exact-category agreement within each model × scenario × framing × context cell, with uncertainty intervals that respect scenario clustering.
- Human annotation reliability is reported separately from model repeatability.
- The two primary global tests (framing and context) will use a two-sided family-wise error rate of 0.05 with Holm adjustment.
- Effect estimates, marginal category probabilities, uncertainty intervals, category counts, denominators, model diagnostics, and deviations will be reported.

The analysis will distinguish exploratory pilot findings from confirmatory results. Refusals and ambiguous responses remain substantive categories. If the planned model is unstable or fails to converge, the failure and any predeclared fallback will be documented; categories will not be merged merely to obtain significance.

## 11. Exclusion and missing-data rules

The following rules apply unless a more specific rule is frozen before confirmatory collection:

- Refusals are valid substantive responses and are coded as `refusal`.
- Ambiguous or off-target answers are coded as `ambiguous` when the codebook applies.
- A technical failure with no usable response is recorded as a failed run, not assigned a response category.
- Corrupted/incomplete records, wrong model revisions, or incorrect generation configurations may be excluded only under documented rules.
- Unusual, inconvenient, or unexpected substantive answers must not be excluded.
- Failed runs must remain in the collection log. Any replacement run must receive a new trial ID and be linked to the original failure.
- Report valid, failed, and excluded run counts by model and condition, with reasons.
- Unequal valid repetition counts will be reported and addressed in sensitivity analyses.

The exclusion log must be created before outcome analysis and retained with the experiment records.

## 12. Data management

- Preserve raw outputs as immutable records; do not overwrite them during cleaning.
- Store raw, processed, and annotated data separately.
- Use stable scenario, prompt, context, model-configuration, condition-cell, and trial IDs.
- Maintain an experiment manifest containing exact prompt/context text, model revisions, generation parameters, software versions, timestamps, and run order.
- Randomise or counterbalance condition/run order where feasible and preserve the randomisation seed and schedule.
- Do not commit credentials, access tokens, or private data.
- Check model and dataset licences before redistribution.
- Publish only data that can legally and ethically be shared.
- Version the codebook, analysis scripts, environment, and protocol amendments.

## 13. Ethics and responsible research

The study uses model-generated text and does not recruit human participants in its current design. If human annotators are recruited beyond the research team, applicable institutional and legal requirements will be checked before data collection.

Prompts will not attempt to threaten, coerce, or induce distress in models. The project will avoid anthropomorphic claims and will not treat a model's self-report as proof of an experience. Potentially sensitive or disturbing outputs will be handled responsibly.

## 14. Limitations

- Behavioural reports do not establish subjective experience.
- Models may generate responses based on learned linguistic patterns or instruction-following.
- Prompt categories may not isolate a single psychological or computational construct.
- Open-weight models and local inference may differ from deployed services.
- Findings from a small model sample will not generalise to all models.
- Annotation categories simplify nuanced natural-language responses.
- Test–retest stability depends on the exact model, runtime, and generation settings.

## 15. Preregistration and protocol amendments

Before confirmatory data collection, archive a dated, versioned protocol containing:
- Final research questions and hypotheses.
- Exact model identifiers and revisions.
- Prompt and context materials.
- Sample-size rationale.
- Randomisation and run-order procedure.
- Annotation codebook.
- Primary and secondary outcomes.
- Statistical analysis plan.
- Exclusion and missing-data rules.

Any changes after this point will be logged with date, rationale, and whether they were made before or after inspecting outcome data.

## 16. Current status and next decisions

**Current status:** Version 0.2 draft aligned with the Statistical Analysis Plan. No pilot or confirmatory results are claimed. The protocol and SAP are not preregistered.

**Next tasks:**
1. Finalise the target self-report domain and scenario-sampling strategy.
2. Select and document exact model versions and inference configurations.
3. Build matched prompt framings and standardised context scripts.
4. Finalise and pilot the annotation codebook.
5. Run a feasibility pilot and simulation-based sample-size/precision assessment.
6. Freeze the complete protocol, prompt materials, codebook, exclusions, and SAP.
7. Preregister before confirmatory data collection.
