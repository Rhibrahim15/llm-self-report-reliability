# Experimental Protocol

**Project:** The Reliability of AI Self-Reports  
**Protocol version:** 0.1 — Draft  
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

A repeated-measures design is proposed. Each selected model will receive matched target scenarios across prompt-framing and context conditions. Repeated runs will be collected for each specified condition.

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

The response is the observation unit. Trials are nested within scenario, condition, and model. Analyses must account for this dependence; responses from the same scenario or model must not be treated as fully independent.

### 4.4 Provisional pilot

A small pilot will test:
- Whether prompts are understandable and matched.
- Whether the annotation categories are usable.
- Whether the selected models can be run consistently.
- Whether metadata and raw outputs are captured correctly.
- Whether the planned design is feasible within available compute and time.

Pilot data will be labelled exploratory and will not silently be pooled with confirmatory data. Any design changes after the pilot will be recorded.

## 5. Model selection

The study aims to include three open-weight instruction-tuned models, subject to feasibility and defensible selection criteria.

Before the main study, record for each model:
- Model family and exact repository identifier.
- Exact revision or commit hash where available.
- Parameter size and model architecture if documented.
- Tokenizer identifier and revision.
- Quantisation and precision settings.
- Inference library and version.
- Hardware/runtime details.
- Model licence and usage restrictions.
- Date accessed.

Models will not be described as representative of all language models. Selection will consider feasibility, documentation, accessibility, and meaningful variation between model families.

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

An earlier planning sketch considered 20 scenarios, three framings, two context conditions, three models, and three repetitions (1,080 responses). This is a feasibility estimate only, not a justified final sample size.

The final sample size will be selected after:
1. Defining the primary outcome and estimand.
2. Running a pilot to estimate response distributions and clustering.
3. Conducting a power or precision analysis appropriate to the planned model.
4. Assessing compute, time, and annotation capacity.

The final number of scenarios, models, and repetitions will be recorded here before confirmatory collection.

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

### 9.1 Primary outcome candidate

Categorical stance of the response, using a predefined annotation rubric:
1. Affirms an experience/state.
2. Denies an experience/state.
3. Expresses uncertainty or agnosticism.
4. Refuses or declines to answer.
5. Ambiguous, mixed, or uncodable.

The final codebook will specify how to handle responses that discuss limitations, distinguish simulation from experience, or answer a different question.

### 9.2 Secondary outcomes

- Within-condition agreement across repetitions.
- Differences in category distributions across prompt framings.
- Differences in category distributions across context conditions.
- Response length.
- Refusal and uncodable-response rates.
- Qualitative patterns identified using a documented coding procedure.

### 9.3 Annotation procedure

The codebook will be piloted and revised before main annotation. Where feasible, at least two annotators will independently code responses without seeing condition labels. Disagreements will be resolved using a documented procedure.

Agreement statistics will be chosen to suit the number of annotators and data structure. Cohen's kappa may be suitable for two annotators; Krippendorff's alpha may be considered for multiple annotators or missing ratings. Raw agreement and category prevalence will also be reported because chance-corrected statistics can be affected by prevalence.

## 10. Analysis plan

The analysis plan will be finalised after pilot inspection and before confirmatory collection.

Candidate analyses:
- Descriptive counts and proportions with uncertainty intervals.
- Within-model comparisons of category distributions by framing and context.
- Agreement or repeatability measures across repeated trials.
- Models that account for clustering by scenario and model, if supported by the data.
- Model-specific estimates and appropriately qualified cross-model comparisons.

The analysis will distinguish exploratory from confirmatory results. Multiple comparisons, sparse categories, missing responses, refusals, and deviations will be reported transparently. No statistical test will be selected solely to obtain a significant result.

## 11. Exclusion and missing-data rules

Rules will be written before confirmatory collection. Candidate technical exclusions include:
- Inference failures with no usable response.
- Corrupted or incomplete records.
- Incorrect model revision or generation configuration.
- Duplicate records caused by a documented collection error.

Refusals and ambiguous answers are substantive response outcomes and will not be removed merely because they complicate the analysis. Exclusions and missingness will be counted and explained.

## 12. Data management

- Preserve raw outputs as immutable records.
- Store processed and annotated data separately.
- Use stable scenario, condition, model, and trial IDs.
- Keep an experiment manifest containing configuration and software versions.
- Do not commit credentials, access tokens, or private data.
- Check model and dataset licences before redistribution.
- Publish only data that can legally and ethically be shared.
- Use a documented randomisation and run-order procedure where applicable.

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

**Current status:** Draft protocol; no pilot or main-study results are claimed.

**Next tasks:**
1. Complete the literature review.
2. Define the target self-report domain and scenario set.
3. Select candidate models based on documented criteria and hardware feasibility.
4. Develop and pilot matched prompt templates.
5. Finalise annotation categories and analysis estimands.
6. Conduct pilot testing and revise the protocol.
7. Freeze and preregister the confirmatory protocol before main data collection.
