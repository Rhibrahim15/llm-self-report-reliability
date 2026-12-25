# Reproducibility environment check

**Status: local rerun passed; isolated clean-install check blocked by network access.**

## What was rerun

The analysis logic in `notebooks/03_textual_analysis.ipynb` was executed in a fresh Python process against the published analysis and annotation CSVs. The run rechecked the dataset assertions, response-length calculation, per-cell TF-IDF cosine similarity, and all six heuristic keyword screens.

## Environment used for the successful local rerun

- Python 3.13.5
- NumPy 2.3.5
- pandas 2.2.3
- scikit-learn 1.8.0

These versions are recorded in `requirements-analysis.txt`. The runtime process was fresh, but its installed packages came from the pre-existing environment; this is **not** an isolated dependency installation.

## Results

- 240 response rows; 240 unique trial IDs.
- 240 annotation rows; 240 unique annotation IDs; the two annotation-ID sets match.
- 24 condition cells, each containing 10 responses.
- All 240 categorical labels are `denies`.
- All records have completed status.
- Mean word count: 167.4333; sample SD: 71.7236; range: 58–435.
- Mean of the 24 cell-level mean TF-IDF cosine similarities: 0.459914.
- SD across the 24 cell-level means: 0.034221.
- Minimum and maximum cell means: 0.404719 and 0.545951.
- Heuristic keyword counts: explicit subjective experience 237; emotion/affect 240; biological/human comparison 195; computational/functional explanation 231; epistemic limitation/uncertainty 1; simulation/expression distinction 131.

The rerun reproduced the previously reported numerical summaries.

## Why a clean installation remains pending

A new virtual environment was created, but package installation could not reach the Python package index because outbound network/DNS access was unavailable. No claim of a successful clean-install reproduction is made.

## Reproduce in an internet-enabled environment

From the repository root, with Python 3.11 or newer:

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-analysis.txt
python -m pip install jupyter
jupyter nbconvert --to notebook --execute notebooks/03_textual_analysis.ipynb --output /tmp/03_textual_analysis.executed.ipynb
```

The notebook expects the published analysis and annotation CSVs at their documented repository paths. The successful local rerun verifies the calculations against those files; it does not validate the full model-generation pipeline or independently recreate the original GPU collection run.
