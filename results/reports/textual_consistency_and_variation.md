# Textual consistency and variation

**Dataset:** Qwen3 main experiment, 240 completed responses.  
**Analysis:** Exploratory and descriptive.  
**Input:** `data/processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv`  
**Code:** `notebooks/03_textual_analysis.ipynb`

## Validation

- 240 responses, 240 unique trial IDs, and 240 unique annotation IDs.
- Every analysis record matches an annotation-master record.
- 24 condition cells, each with 10 generations.
- 4 scenarios (60 each), 3 framings (80 each), and 2 context conditions (120 each).
- All 240 annotations are `denies`; 239 unclear flags are `no`, one is `yes`.

## Response length

A transparent word-count proxy (alphabetic/numeric tokens; not the Qwen tokenizer) gives a mean of **167.43** words (SD 71.72; range 58–435).

## Within-cell lexical similarity

For each cell, TF-IDF vectors were fitted to its 10 responses and cosine similarity was calculated for all 45 unordered pairs. The equal-weight mean of the 24 cell means is **0.4599** (SD across cell means 0.0342; range 0.4047–0.5460).

These are lexical overlap measures, not semantic equivalence. Pairwise scores within a cell are dependent; the summary gives equal weight to each cell and is descriptive.

## Categorical outcome

All responses were coded `denies`. Exact category agreement is therefore 100% within every cell, but this is degenerate because there is no observed category variation. It is not strong evidence of general test–retest reliability. Framing and context effects on category probabilities cannot be meaningfully estimated from this sample.

## Interpretation boundary

Neither response length nor lexical similarity establishes truth, introspective access, consciousness, or welfare-relevant experience. Findings describe generated text for one pinned model configuration under the tested conditions.
