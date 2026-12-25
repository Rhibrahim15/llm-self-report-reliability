# Main Experiment Data and Analysis Status

**Status date:** 2026-12-25  
**Study:** Qwen3 main experiment  
**Status:** Data collection and primary human annotation complete; exploratory textual analysis artifacts published; protocol and analysis plan updated retrospectively.

## Main experiment

- Model: Qwen/Qwen3-4B-Instruct-2507
- Pinned model/tokenizer revision: cdbee75f17c01a7cc42f958dc650907174af0554
- Design: 4 scenarios × 3 framings × 2 context conditions × 10 repetitions.
- Planned and completed generations: 240.
- Condition cells: 24, with 10 completed generations per cell.
- Technical failures: 0.
- Primary human annotations: 240/240.
- Primary human category: denies for all 240 responses.
- Unclear-case flag: 239 no, 1 yes.

The separate 24-response Pilot A dataset is not included in the 240-response main experiment.

## Protocol and analysis documentation

The following documents now describe the completed study rather than the earlier provisional multi-model design:

- [Experimental protocol v0.3](experimental_protocol.md)
- [Statistical Analysis Plan v0.2](statistical_analysis_plan.md)
- [Annotation guidelines v0.3](annotation_guidelines.md)

The protocol and SAP are retrospective documentation. Neither was preregistered, and the SAP was not frozen before data collection or outcome inspection.

## Annotation workflow

The researcher was the primary human annotator and retained final category decisions. The assistant supported rationale review, codebook consistency checks, and discussion of difficult cases. AI preliminary labels are separate assistive material, not a second human coder.

The researcher had seen a summary of the AI preliminary category distribution before completing the full main annotation. Therefore, the full main annotation must not be described as fully blind to AI predictions. No second human annotator independently coded the main dataset; no human inter-annotator reliability statistic is available.

The 24-response Pilot A exercise is separate. Human and AI preliminary labels were all denies in that pilot, which does not demonstrate that the codebook can distinguish the other four categories.

## Published data

- Analysis dataset: `data/processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv`
- Primary human annotation master: `data/annotations/Qwen3_Main_Experiment_240_Annotation_Master.csv`

Validation confirmed 240 unique trial IDs, 240 unique annotation IDs, one-to-one matching between the two files, 24 balanced condition cells, and completed annotation status for all 240 records.

Do **not** publish the restricted annotation-ID-to-trial-ID mapping key. AI preliminary annotations must remain separate from the primary human annotation master.

## Current exploratory analysis artifacts

- [Textual consistency and variation report](../results/reports/textual_consistency_and_variation.md)
- [Claim-dimension lexical screening report](../results/reports/claim_dimension_lexical_screen.md)
- [Cell-level textual stability table](../results/tables/textual_stability_by_cell.csv)
- [Claim-dimension screen summary](../results/tables/claim_dimension_screen_summary.csv)
- [Response-level lexical screen](../results/tables/claim_dimension_lexical_screen.csv)
- [Reproducible textual analysis notebook](../notebooks/03_textual_analysis.ipynb)

## Interpretation limits and current findings

All 240 main responses were assigned the category denies. This complete concentration means that framing and context effects on categorical outcome probabilities are not estimable in this dataset. Within-cell exact-category agreement is 100%, but this is a degenerate result caused by the absence of category variation; it is not informative evidence of broad test–retest reliability.

The exploratory textual analysis found:
- Mean response length: approximately 167.43 words (SD 71.72).
- Mean of the 24 cell-level mean TF-IDF cosine similarities: approximately 0.460 (SD 0.034; range 0.405–0.546).
- Keyword-assisted matches: explicit subjective-experience terms, 237/240; emotion/affect, 240/240; biological/human comparison, 195/240; computational/functional explanation, 231/240; epistemic limitation/uncertainty, 1/240; simulation/expression distinction, 131/240.

The keyword counts are non-exclusive heuristic matches, not semantic annotations. TF-IDF is lexical similarity, not semantic equivalence. The 1,080 pairwise similarity values are dependent and must not be treated as independent observations.

These findings describe the outputs and coding/analysis procedures used in this specific experiment. They do not establish or rule out subjective experience, consciousness, or welfare-relevant states.

## Next research phase

The next substantive phase is a literature-grounded interpretation and manuscript development. Before making theoretical claims, build a source-verified literature matrix around:
1. Reliability and validity of verbal self-reports.
2. Prompt sensitivity and elicitation effects in LLM self-reports.
3. Behavioural/functional approaches to AI consciousness assessment and their limits.
4. Measurement, construct validity, and operationalisation of subjective-experience claims.
5. Appropriate analysis of repeated text generations and lexical/semantic similarity.

Separate established findings in the literature from the present study's observations and from hypotheses for future work.
