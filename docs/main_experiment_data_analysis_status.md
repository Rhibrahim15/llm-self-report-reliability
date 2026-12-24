# Main Experiment Data and Analysis Status

**Status date:** 2026-12-24  
**Study:** Qwen3 main experiment  
**Status:** Data collection and primary annotation complete; exploratory analysis in progress.

## Main experiment

- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Pinned model/tokenizer revision: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Design: 4 scenarios × 3 framings × 2 context conditions × 10 repetitions.
- Planned and completed generations: 240.
- Condition cells: 24, with 10 completed generations per cell.
- Technical failures in the completed main dataset: 0.
- Main annotations: 240/240.
- Primary human category: `denies` for all 240 responses.
- Unclear-case flag: 239 `no`, 1 `yes`.

The separate 24-response Pilot A dataset is not included in the 240-response main dataset.

## Annotation workflow

The user acted as the primary human annotator. The assistant supported rationale review and consistency checking. AI preliminary labels, where produced, are separate assistive material and are not represented as a second human annotator or as independent human inter-rater data. No human–AI agreement statistic is presented as human inter-rater reliability.

## Current analysis artifacts

- Textual consistency and variation report: `results/reports/textual_consistency_and_variation.md`
- Claim-dimension lexical screening report: `results/reports/claim_dimension_lexical_screen.md`
- Cell-level textual stability table: `results/tables/textual_stability_by_cell.csv`
- Claim-dimension screen summary: `results/tables/claim_dimension_screen_summary.csv`
- Response-level lexical screen: `results/tables/claim_dimension_lexical_screen.csv`

## Data publication and access

The analysis-ready dataset and reviewed annotation master are intended for versioned storage under `data/processed/` and `data/annotations/`, respectively, subject to applicable model-output licensing and research-data review.

Do **not** publish the restricted annotation-ID-to-trial-ID mapping key. Do not describe local or uncommitted files as repository contents. Confirm each data file appears in the repository tree after upload.

## Interpretation limits

All-denial category prevalence is a property of the observed generated responses and the applied coding procedure. It does not establish whether Qwen3 has or lacks subjective experience. TF-IDF similarity and keyword matching are exploratory lexical measures, not semantic consistency or consciousness measures.
