# Data

The repository contains two public CSV files for the completed 240-response study:

- `processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv` — analysis-ready records.
- `annotations/Qwen3_Main_Experiment_240_Annotation_Master.csv` — primary human annotation records.

The two files contain matching annotation IDs and response text. Their provenance and checksums are recorded in [the data audit](../docs/data_provenance_and_checksums.md).

Raw response JSONL files and the restricted ID-to-trial mapping key are not included. Their release or controlled-access status has not yet been decided.

Do not edit the committed source records by hand. If a correction is necessary, document its reason, update the provenance record and regenerate any affected analysis outputs.
