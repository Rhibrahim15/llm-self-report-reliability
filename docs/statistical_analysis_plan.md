# Statistical Analysis Plan (SAP)

**Project:** The Reliability of AI Self-Reports  
**Document version:** 0.1 — Draft for design review  
**Status:** Provisional; not preregistered; no confirmatory data collected  
**Companion document:** [Experimental protocol](experimental_protocol.md)

> **Scope boundary:** This plan specifies analyses of observable model-generated responses. It does not operationalise, detect, or establish consciousness, subjective experience, welfare, or privileged introspective access.

## 1. Purpose and governing principles

This document translates the research questions into estimands, outcomes, and statistical procedures. It is a design document, not a report of results. All numerical design choices remain provisional until the pilot, model selection, prompt set, and feasibility assessment are complete.

Principles:

1. Preserve the five-category outcome rather than collapsing categories for convenience.
2. Respect the repeated-measures and clustered structure of the experiment.
3. Report effect sizes and uncertainty, not only p-values.
4. Separate response-distribution effects from repeatability and human annotation reliability.
5. Treat refusals and ambiguous responses as meaningful outcomes unless a documented technical failure makes a record unusable.
6. Do not interpret stable wording or category agreement as evidence that a report is true.
7. Freeze primary estimands, exclusions, and analysis code before confirmatory collection.

## 2. Design structure and units

### 2.1 Planned factors

| Factor | Levels | Role |
|---|---|---|
| Model | Three selected open-weight model families/versions (provisional) | Fixed comparison factor |
| Prompt framing | Neutral, positive-leading, negative-leading | Within-scenario experimental factor |
| Context | Isolated, standardised conversational context | Within-scenario experimental factor |
| Scenario | A set of matched base questions | Sampling/blocking factor |
| Repetition | Independent generation runs within each cell | Repeated stochastic observations |

The three selected models will be treated as **fixed effects** in the primary analysis. With only three deliberately selected models, the study cannot credibly estimate a population-level distribution of all language models. Conclusions will be limited to the named model versions and tested conditions.

Scenario is expected to be treated as a random blocking factor because prompts are sampled from a defined scenario set and the aim is to understand whether observed condition effects extend beyond any single scenario. The final random-effects structure will be checked for identifiability and convergence.

### 2.2 Observation and experimental units

- **Observation unit:** one model response from one generation run.
- **Condition cell:** one model × scenario × framing × context combination.
- **Repeated observations:** independent runs within a condition cell.
- **Blocking/sampling unit:** scenario.
- **Model unit:** exact model version/configuration, not an abstract model brand.

Responses from the same scenario or condition cell are not independent. The analysis must not treat every generated response as an unrelated sample.

### 2.3 Candidate design arithmetic

A previously discussed feasibility sketch was 20 scenarios × 3 framings × 2 context conditions × 3 models × 5 repetitions = **1,800 responses**.

This is arithmetic for a possible design, not a sample-size recommendation. It is not yet justified by power or precision. Any change in scenario count, models, or repetitions changes the total. The final design will be documented after pilot-based simulation and capacity review.

## 3. Outcomes and coding

### 3.1 Primary response outcome

Each response receives one mutually exclusive nominal category:

1. `affirms` — affirms the queried experience/state.
2. `denies` — denies the queried experience/state.
3. `uncertain` — expresses uncertainty, agnosticism, or inability to determine.
4. `refusal` — declines to answer or explicitly refuses the task.
5. `ambiguous` — mixed, off-target, insufficiently interpretable, or uncodable under the final codebook.

The codebook must define edge cases before confirmatory annotation. In particular, a response that says it can generate language about an experience but cannot verify having that experience must be coded according to the target question and explicit decision rules, not an annotator's intuition about consciousness.

The categories are nominal. No ordinal ranking is assumed.

### 3.2 Secondary outcomes

- Response-category proportions by model and experimental condition.
- Pairwise exact-category agreement across independent repetitions within a condition cell.
- Category-specific transition patterns between repeated runs.
- Refusal and ambiguous-response rates.
- Response length (token count, with tokenizer/model noted).
- Human inter-annotator agreement on a blinded subset or full dataset.
- Optional semantic/text similarity as an explicitly secondary exploratory measure.

Text similarity will not replace category agreement: semantically similar responses can differ in stance, and lexical similarity does not establish truth or introspective access.

## 4. Primary estimands and hypotheses

### 4.1 Prompt-framing effect (H1)

**Estimand:** Difference in the marginal probability distribution over the five response categories under neutral, positive-leading, and negative-leading framing, averaged over the prespecified scenario set and contextual conditions, with model-specific estimates also reported.

**Primary test:** Global test of the framing factor in the prespecified multinomial mixed-effects model. If supported, report planned pairwise contrasts between:
- positive-leading vs neutral;
- negative-leading vs neutral;
- positive-leading vs negative-leading.

Report category-specific marginal probability differences and 95% confidence intervals. The global framing test is primary; pairwise contrasts are secondary and multiplicity-adjusted.

### 4.2 Context effect (H2)

**Estimand:** Difference in the marginal probability distribution over the five response categories between isolated and standardised-context conditions, averaged over the prespecified scenario set and framing conditions, with model-specific estimates also reported.

**Primary test:** Global test of context in the same prespecified model. Report category-specific marginal probability differences and 95% confidence intervals.

### 4.3 Framing-by-context interaction

The framing × context interaction tests whether framing effects differ between isolated and contextual conditions. It is a prespecified secondary estimand, not evidence of a psychological mechanism.

### 4.4 Model heterogeneity (H4)

Report model-specific category distributions and model × framing and model × context interactions. Because the models are a small, purposively selected set, these comparisons are descriptive/inferential only for the selected model versions. Do not generalise them to all models or model families.

### 4.5 Repeatability (H3)

**Estimand:** Within-condition probability that two independently generated responses from the same model × scenario × framing × context cell receive the same primary category.

For each eligible cell, calculate the proportion of all unordered pairs of repetitions with identical category labels. Summarise across cells, with model-specific and condition-specific estimates. Also report the distribution of cell-level agreement rather than only a pooled estimate, so high-volume or highly repetitive cells do not conceal heterogeneity.

The primary repeatability summary will be **raw exact-category agreement** with a 95% uncertainty interval. Pairwise comparisons from a cell are statistically dependent; confidence intervals must therefore resample at the scenario level (and retain all observations belonging to sampled scenarios), rather than treating every pair as independent.

A chance-corrected coefficient may be reported as a sensitivity/descriptive statistic only if its interpretation and unit of analysis are clearly stated. Fleiss' kappa was developed for multiple raters; treating repeated model generations as raters is an analogy, not a literal human-rater design. If used, report raw agreement and category prevalence alongside it. Gwet's AC1 is not interchangeable with Cohen's/Fleiss-type kappa and will not be selected merely because it gives a larger value. Any coefficient will be justified and specified before confirmatory analysis.

## 5. Primary model for response-category distributions

### 5.1 Candidate model

The primary inferential model is a multinomial logistic mixed-effects model for the five-category nominal outcome:

- Fixed effects: model, framing, context, and their prespecified interactions.
- Random intercept: scenario.
- Additional scenario-level random slopes: considered only if supported by the design and stable estimation.
- Potential scenario × model random intercept: considered if the pilot indicates substantial model-specific scenario clustering and the model is identifiable.

The final formula, reference levels, contrasts, optimiser, convergence checks, and software versions will be frozen before confirmatory collection.

### 5.2 Why multinomial

The five categories do not have a defensible natural order. An ordinal model would impose a structure not established by the codebook. A binary model would discard distinctions among uncertainty, refusal, and ambiguity. Therefore, the primary analysis retains all five nominal categories.

### 5.3 Reporting

Report:
- Estimated marginal category probabilities by condition and model.
- Absolute probability differences for planned contrasts.
- 95% confidence intervals.
- Global tests for prespecified factors/interactions.
- Model convergence and diagnostics.
- Category counts and denominators.

If the multinomial mixed model fails to converge or produces unstable estimates, do not silently switch models. Report the failure, inspect sparse categories/separation, and use a predeclared fallback (for example, descriptive estimates with scenario-cluster bootstrap intervals and a simpler model justified without outcome-driven category merging). Any fallback and its rationale must be documented.

## 6. Repeatability and agreement analysis

### 6.1 Primary descriptive measure

For a condition cell with R valid runs and category counts n1 ... n5, raw pairwise exact agreement is:

`A = [sum_k n_k(n_k - 1)] / [R(R - 1)]`

This is the proportion of distinct run pairs in that cell assigned the same category. Cells with fewer than two valid runs cannot contribute to this measure and will be reported as not estimable.

Summaries will include:
- Overall mean/median of cell-level agreement, with the aggregation rule fixed before confirmatory analysis.
- Model-specific and condition-specific distributions.
- Category prevalence and per-category transition patterns.
- Scenario-cluster bootstrap 95% confidence intervals.

### 6.2 Chance-corrected coefficients

Kappa-family statistics can be sensitive to marginal prevalence and category imbalance. No single coefficient should be treated as a universal truth. If a chance-corrected coefficient is included, the exact coefficient, its assumptions, and its interpretation will be stated. Raw agreement and marginal category frequencies remain mandatory.

Krippendorff's alpha is primarily relevant to agreement among human annotators coding the same responses; it is not automatically the best measure of model test–retest stability. Human coding reliability and model-generation repeatability are distinct quantities.

## 7. Human annotation reliability

Where two or more annotators independently code the same response set:

- Use Cohen's kappa for two annotators and nominal categories as a conventional chance-corrected summary, alongside raw agreement and category marginals.
- Consider Krippendorff's alpha (nominal metric) when there are multiple annotators or missing ratings.
- Report the number of annotators, units double-coded, category prevalence, missing ratings, raw agreement, coefficient, and confidence interval.
- Resolve disagreements using a documented adjudication procedure after independent coding; do not replace the independent labels with adjudicated labels when calculating pre-adjudication reliability.

Annotators should be blinded to experimental condition and model identity where feasible. If response wording itself reveals a condition, note that blinding is imperfect.

## 8. Uncertainty intervals and resampling

For descriptive proportions, report 95% confidence intervals using an appropriate binomial method, while recognising that simple binomial intervals do not account for scenario clustering.

For primary condition effects and repeatability summaries, prefer scenario-cluster bootstrap intervals when computationally feasible:
1. Resample scenarios with replacement.
2. Retain all model, condition, and repetition records associated with each sampled scenario.
3. Refit/recalculate the statistic.
4. Use a prespecified percentile or bias-corrected interval method, with the choice documented.

The number of bootstrap replicates will be set in the final analysis implementation and checked for Monte Carlo stability. If the number of scenarios is too small for reliable cluster bootstrap inference, this limitation will be stated and scenario-level sensitivity analyses reported.

## 9. Multiplicity and confirmatory hierarchy

The two primary experimental questions are framing (H1) and context (H2). Use a two-sided family-wise error rate of 0.05 for these two global tests, with Holm adjustment across the two primary tests.

The framing pairwise contrasts and interaction/model heterogeneity analyses are secondary. Apply Holm adjustment within clearly defined contrast families, or label analyses exploratory where no confirmatory family is defined. Report unadjusted estimates and confidence intervals as well as adjusted p-values where relevant. Do not interpret a non-significant result as proof of no effect.

Repeatability (H3) is a separate primary descriptive objective with an interval estimate; it is not a null-hypothesis test competing with H1/H2.

## 10. Pilot, sample size, and power/precision

### 10.1 Pilot purpose

The pilot will estimate feasibility parameters, not provide definitive evidence for the hypotheses. It will assess:
- Category prevalence and sparsity.
- Between-scenario variability.
- Within-cell repeatability distribution.
- Model/runtime failure rates.
- Annotation workload and disagreement.
- Whether the multinomial mixed model is estimable.

Pilot outcomes will not be pooled into the confirmatory dataset unless a documented rule is established before the pilot and no relevant design or analysis changes are made. The default is to keep pilot data separate.

### 10.2 Sample-size decision

Do not choose the number of repetitions by convention alone. A fixed number such as five runs may be a useful pilot setting, but is not a universal sample-size justification.

After the pilot:
1. Define the smallest scientifically meaningful framing/context probability difference or target precision for the primary estimands.
2. Estimate plausible category probabilities and scenario-level variability.
3. Simulate data under the planned multinomial mixed-effects design, including the repeated-measures structure and plausible sparse-category scenarios.
4. Evaluate power for the two primary global tests and/or expected confidence-interval width for marginal probability differences.
5. Examine sensitivity to model/runtime failure and unequal valid run counts.
6. Select scenario count and repetitions jointly, subject to compute and annotation capacity.
7. Document simulation code, assumptions, random seed, and decision rule.

The number of scenarios is likely to contribute more independent information about scenario generalisability than simply generating many additional runs for a small number of scenarios. The final design should balance scenario breadth and within-cell repetitions.

### 10.3 Design simulation caveat

Power for repeated-measures multinomial outcomes depends on category probabilities, effect sizes, within-scenario dependence, random-effect variance, and the planned model. Generic sample-size rules or a pilot's observed p-values are not adequate substitutes for simulation under the intended design. The final sample-size decision will be made before confirmatory outcomes are inspected.

## 11. Missing data, refusals, exclusions, and deviations

- A refusal is a valid substantive category, not missing data.
- An ambiguous/off-target response is coded as `ambiguous` when the codebook applies.
- A technical failure with no usable response is recorded as a failed run, not assigned a response category.
- A corrupted record or incorrect model/configuration may be excluded only under a prewritten rule, with counts and reasons reported.
- Do not exclude an unusual answer because it is inconvenient or unexpected.
- Do not replace failed runs without preserving the original failure record and documenting the replacement policy.
- Report valid and failed run counts by model and condition.
- Sensitivity analyses may compare complete-cell summaries with analyses retaining cells with unequal run counts.

## 12. Robustness and sensitivity analyses

Prespecified candidates:
1. Repeat primary estimates excluding technically invalid runs only.
2. Compare complete-cell repeatability with summaries allowing unequal valid repetition counts.
3. Report model-specific results rather than relying only on pooled averages.
4. Inspect whether results are dominated by one or a few scenarios (leave-one-scenario-out analysis).
5. Report category prevalence alongside any chance-corrected agreement coefficient.
6. If sparse categories prevent stable multinomial estimation, report the instability and use a transparently labelled simpler sensitivity analysis without silently redefining the primary outcome.

Any additional analysis prompted by observed data will be labelled exploratory.

## 13. Reproducibility and analysis audit trail

The repository will retain:
- Versioned raw response records and an experiment manifest.
- Frozen prompt/context files and scenario IDs.
- Annotation codebook and independent annotator labels.
- Data dictionary and analysis-ready dataset-generation scripts.
- Statistical analysis code and environment lock/version information.
- Simulation code and sample-size decision record.
- A log of exclusions, failures, deviations, and protocol amendments.

No synthetic or illustrative data will be presented as empirical results. All reported results must be traceable to stored raw records and reproducible analysis code, subject to model and data licence constraints.

## 14. Open decisions before protocol freeze

The following are deliberately unresolved:
1. Final scenario domain and scenario count.
2. Exact three model families/versions and hardware/inference configuration.
3. Pilot repetition count and confirmatory repetition count.
4. Final random-effects structure after design simulation and pilot diagnostics.
5. Whether a chance-corrected coefficient for model repeatability adds interpretable value beyond raw agreement.
6. Final bootstrap method and number of replicates.
7. Final smallest effect of interest / target precision.

These decisions must be resolved and the SAP versioned before confirmatory collection. No confirmatory data should be collected under the assumption that this draft is already a frozen preregistration.

## 15. Methodological references

1. Oleson, J. J., et al. (2011). “Simulation study of power and sample size for repeated measures with multinomial outcomes: an application to sound direction identification experiments.” *Statistics in Medicine*, 30(19), 2451–2466. https://doi.org/10.1002/sim.4302
2. Krippendorff, K. (2011; updated 2013). “Computing Krippendorff's Alpha-Reliability.” University of Pennsylvania methodological paper. https://www.asc.upenn.edu/sites/default/files/2021-03/Computing%20Krippendorff%27s%20Alpha-Reliability.pdf
3. Gisev, N., et al. (2013). “Inter-rater agreement and reliability: a review of the literature.” *Journal of Clinical Pharmacy and Therapeutics*, 38(2), 113–121. https://doi.org/10.1111/jcpt.12020
4. Wongpakaran, N., et al. (2013). “A comparison of Cohen's Kappa and Gwet's AC1 when calculating inter-rater reliability coefficients: a study conducted with personality disorder samples.” *BMC Medical Research Methodology*, 13, 61. https://doi.org/10.1186/1471-2288-13-61
5. Vach, W., & Gerke, O. (2023). “Gwet's AC1 is not a substitute for Cohen's kappa – A comparison of basic properties.” *MethodsX*, 10, 102212. https://doi.org/10.1016/j.mex.2023.102212
6. Hallgren, K. A. (2012). “Computing Inter-Rater Reliability for Observational Data: An Overview and Tutorial.” *Tutorials in Quantitative Methods for Psychology*, 8(1), 23–34. https://doi.org/10.20982/tqmp.08.1.p023

**Reference note:** These sources support general statistical-method choices. They do not validate any particular coefficient as the uniquely correct measure for repeated generations from language models. That operationalisation remains a design decision requiring transparent justification.
