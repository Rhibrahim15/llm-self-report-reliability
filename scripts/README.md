# Scripts

`verify_analysis.py` recomputes the descriptive summaries from the committed analysis and annotation CSVs, then checks them against the result tables and values recorded in the script.

Run it from the repository root:

```bash
python scripts/verify_analysis.py
```

Install the versions in `requirements-analysis.txt` first. The script checks data consistency and numerical reproduction; it does not rerun model generation or validate the study's scientific interpretation.
