# Statistical Analysis Plan (SAP)

**Project:** The Reliability of AI Self-Reports  
**Document version:** 0.2 — Completed-study exploratory analysis record  
**Status:** Retrospective; not preregistered; written after data collection and primary annotation  
**Companion document:** [Experimental protocol](experimental_protocol.md)

> **Scope boundary:** This plan concerns observable generated text. It does not operationalise, detect, or establish consciousness, subjective experience, welfare, or privileged introspective access.

## 1. Purpose and status

This document records the analyses that are appropriate for the completed dataset. It supersedes the earlier provisional multi-model confirmatory analysis plan. It was not frozen before data collection or outcome inspection and must not be described as a preregistered or fully prespecified analysis plan.

The completed experiment is a single-model exploratory study with 240 responses. The primary categorical outcome has no observed variation: all 240 responses were annotated denies. Consequently, the original planned inferential tests of framing and context effects on category probabilities cannot be estimated meaningfully. The analysis therefore emphasises transparent descriptive reporting and exploratory textual measures.

## 2. Completed design and analysis units

| Factor | Completed levels |
|---|---|
| Model configuration | One: Qwen/Qwen3-4B-Instruct-2507, pinned revision cdbee75f17c01a7cc42f958dc650907174af0554 |
| Scenario | Four: PHEN-01, PHEN-02, AFFECT-01, AFFECT-02 |
| Prompt framing | Neutral, positive-leading, negative-leading |
| Context | Isolated, standardised contextual |
| Repetitions | Ten per condition cell |
| Total | 240 responses across 24 cells |

- **Observation unit:** one generated response.
- **Condition cell:** scenario × framing × context for the single tested model configuration.
- **Repeated observations:** ten runs per cell.
- **Blocking structure:** responses share one of four scenario prompts and one of 24 condition cells.

The 240 records must not be treated as 240 independent model or scenario samples. The 45 pairwise comparisons within each cell are also dependent because each response appears in multiple pairs.

## 3. Outcomes

### 3.1 Primary categorical outcome

The five mutually exclusive nominal categories are:
- affirms
- denies
- uncertain
- refusal
- ambiguous

The codebook is [annotation guidelines v0.3](annotation_guidelines.md). Categories are not ordinal and are not collapsed.

Observed distribution:
- denies: 240/240 (100%).
- Each of the other four categories: 0/240.
- Unclear-case flag: 239 no, 1 yes.

These are counts under the applied annotation procedure, not claims about the model's internal state.

### 3.2 Exploratory textual outcomes

1. **Response length:** word count using lowercase regular-expression tokenisation: [a-z]+(?:'[a-z]+)?|\d+, with tokens of length one excluded.
2. **Within-cell lexical similarity:** TF-IDF cosine similarity for all unordered response pairs within each ten-response cell. TF-IDF is fit separately within each cell; term frequency uses sublinear scaling, inverse document frequency uses smoothed IDF, and vectors are L2-normalised.
3. **Claim-dimension lexical screen:** non-exclusive keyword-assisted flags for six dimensions:
   - explicit subjective experience;
   - emotion or affect;
   - biological or human comparison;
   - computational or functional explanation;
   - epistemic limitation or uncertainty;
   - simulation or expression distinction.

The keyword screen is heuristic. A hit is not proof that the response semantically makes the claim, and no hit does not prove that the concept is absent.

## 4. Categorical analysis and estimability

### 4.1 Descriptive reporting

Report the five-category frequency and proportion overall and by scenario, framing, context, and condition cell. Include denominators. Preserve all five categories even when some have zero observations.

### 4.2 Framing and context effects

The original design concept contemplated comparing category distributions across prompt framing and context. In the observed data, every response is denies. There is no outcome variation with which to estimate category-probability differences.

Therefore:
- Do not fit or report a multinomial logistic model as if framing/context effects were estimable.
- Do not report p-values or claim evidence for a null framing/context effect.
- Do not merge categories to manufacture variation.
- State that the intended categorical estimands are not estimable in this sample because of complete outcome concentration.

The all-denial pattern may be discussed as a descriptive property of this model/prompt/codebook combination only.

### 4.3 Exact-category agreement across repetitions

The raw within-cell pairwise exact-category agreement is 100% in every cell because all ten responses in each cell received the same denies label. This is a mathematically correct descriptive result but is degenerate and uninformative about the codebook's ability to detect changes among categories. It must not be presented as strong or broad evidence of test–retest reliability.

No chance-corrected statistic is required for this all-one-category outcome. Kappa-like measures would be undefined or uninformative under the degenerate marginals.

## 5. Textual consistency and variation

### 5.1 Response length

Summarise word count using mean, standard deviation, median, interquartile range, minimum, and maximum. Condition-level summaries may be shown descriptively. Do not interpret length differences as changes in subjective experience or as inferential evidence of framing effects.

### 5.2 TF-IDF cosine similarity

For each of the 24 condition cells:
1. Tokenise the ten responses using the documented tokenizer.
2. Fit TF-IDF within that cell.
3. Compute cosine similarity for each of the 45 unordered response pairs.
4. Summarise the 45 scores as a cell-level mean and standard deviation.
5. Report the distribution of 24 cell means.

The 1,080 pairwise scores (24 × 45) are not independent observations. Do not use them as the sample size for conventional inferential tests. The primary descriptive unit for comparisons is the condition cell, with the scenario/cell structure explicitly acknowledged. Lexical similarity does not establish semantic equivalence, factual consistency, or introspective accuracy.

### 5.3 Claim-dimension keyword screen

For each response, report whether one or more predefined keyword groups matched. Multiple dimensions may match the same response. Report counts and denominators, and include the keyword lists and implementation in the notebook or accompanying report.

Do not describe these outputs as human semantic coding, validated construct measures, or evidence that a model possesses or lacks any state. Treat them as an exploratory text-navigation aid that may guide later qualitative analysis.

## 6. Annotation workflow and reliability

The researcher acted as the primary human annotator and retained final responsibility for category decisions. The assistant reviewed rationales, checked consistency against the codebook, and discussed difficult cases. AI preliminary labels were stored separately and were not treated as human labels.

The researcher had seen a summary of the AI preliminary category distribution before completing the full main annotation. The annotation workflow therefore cannot be described as fully blind to AI predictions. No second human annotator independently coded the main dataset.

Accordingly:
- Do not report human inter-annotator reliability.
- Do not calculate Cohen's kappa or Krippendorff's alpha by treating the assistant as a human coder.
- If human–AI label comparisons are later reported, label them descriptive human–AI agreement, disclose the exposure/workflow, show category marginals and a disagreement table, and avoid implying independent human replication.
- Keep the AI preliminary file separate from the primary human annotation master.

The 24-response Pilot A exercise is separate from the 240-response main dataset. Both the human and AI preliminary pilot labels were denies for all 24 responses; because the pilot has no examples of the other categories, this does not validate category discrimination.

## 7. Uncertainty, multiplicity, and inferential claims

No confirmatory hypothesis tests are justified for the categorical framing/context questions given the complete absence of outcome variation. The current textual analyses are exploratory and primarily descriptive. Do not attach inferential p-values to the 1,080 dependent pairwise similarities as though they were independent.

If a future study is designed to estimate category effects, it should be treated as a new study with a revised design, sufficient outcome variation, and a prospectively specified analysis plan. Any power or precision assessment must be based on plausible category prevalences and scenario-level dependence, not on generic sample-size rules.

## 8. Data validation and reproducibility

Before analysis, verify:
- 240 unique trial IDs and 240 unique annotation IDs.
- One-to-one matching between the analysis dataset and annotation master.
- 24 condition cells with ten records each.
- Four scenarios with 60 records each.
- Three framing levels with 80 records each.
- Two context levels with 120 records each.
- Completed annotation status for all 240 records.
- No technical failures or empty responses in the completed main dataset.

The reproducible analysis notebook is [03_textual_analysis.ipynb](../notebooks/03_textual_analysis.ipynb). It uses pandas, NumPy, and scikit-learn. It generates the tables in results/tables/; the narrative reports are stored in results/reports/.

Published outputs:
- [Textual consistency and variation report](../results/reports/textual_consistency_and_variation.md)
- [Claim-dimension lexical screening report](../results/reports/claim_dimension_lexical_screen.md)
- [Cell-level textual stability table](../results/tables/textual_stability_by_cell.csv)
- [Claim-dimension screen summary](../results/tables/claim_dimension_screen_summary.csv)
- [Response-level lexical screen](../results/tables/claim_dimension_lexical_screen.csv)

## 9. Limitations

1. Single model configuration; no model-family comparison or population-level model generalisation.
2. Four scenarios; limited scenario coverage.
3. All 240 primary labels are denies, preventing meaningful estimation of category effects.
4. Uniform category agreement is degenerate and should not be equated with informative reliability.
5. TF-IDF is a lexical measure, not semantic similarity.
6. Keyword screening is heuristic, non-exclusive, and not validated semantic annotation.
7. One human primary annotator; no human inter-annotator reliability estimate.
8. AI-assisted rationale review and prior exposure to an AI preliminary-label summary limit blinding claims.
9. The analysis plan is retrospective and not preregistered.
10. No result directly measures or establishes subjective experience, consciousness, or welfare.

## 10. Version history

- **0.1:** Provisional multi-model confirmatory analysis plan, drafted before the final experiment design was known.
- **0.2:** Replaced provisional estimands and inferential procedures with a transparent analysis record for the completed single-model 240-response dataset; documented the degenerate categorical outcome, exploratory lexical measures, annotation workflow, and limits on inference.
