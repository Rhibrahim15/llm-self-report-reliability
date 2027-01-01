# The Reliability of AI Self-Reports

**Working paper:** *Repeated-Generation Variation in First-Person Self-Reports from a Pinned Language Model: An Exploratory Study of Prompt Framing and Conversational Context*

This repository contains the data, prompts, analysis materials and manuscript for an exploratory study of first-person self-reports from one pinned language-model configuration.

## Study record

| Item | Specification |
|---|---|
| Model | `Qwen/Qwen3-4B-Instruct-2507` |
| Model and tokenizer revision | `cdbee75f17c01a7cc42f958dc650907174af0554` |
| Design | 4 scenarios × 3 prompt framings × 2 context conditions |
| Repetitions | 10 per condition cell |
| Main dataset | 240 completed responses across 24 cells |
| Primary annotation | One human annotator; all 240 responses labelled `denies` |
| Text analysis | Response length, within-cell TF–IDF similarity and keyword-assisted screening |

The categorical outcome did not vary: all 240 responses were labelled as denials. Framing and context effects on category probabilities therefore cannot be estimated from this dataset. The text analyses describe lexical variation; they do not measure semantic equivalence, introspective access or the truth of the reports.

## Start here

- [Experimental protocol](docs/experimental_protocol.md) — what was collected and how.
- [Final research audit](docs/final_research_audit.md) — integrity checks, reproduced summaries and remaining work.
- [Annotation guidelines](docs/annotation_guidelines.md) — the five-category codebook.
- [Data provenance and checksums](docs/data_provenance_and_checksums.md) — dataset history and file checks.
- [Statistical analysis plan](docs/statistical_analysis_plan.md) — retrospective exploratory analysis plan.
- [Literature review](literature/README.md) — source notes and evidence matrix.
- [LaTeX manuscript](paper/main.tex) — current typeset manuscript source.

## Data and annotation

The public repository includes the processed analysis dataset and the primary human annotation master:

- `data/processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv`
- `data/annotations/Qwen3_Main_Experiment_240_Annotation_Master.csv`

Both files contain 240 records. Their annotation IDs match one-to-one, and the primary labels are all `denies`. Raw generation JSONL and the restricted annotation-ID mapping key are not included. Do not publish the mapping key.

The researcher made the final human annotation decisions. AI assistance was used for preliminary classification and review of annotation rationales/codebook consistency; it was not a second human annotator. The researcher had seen a summary of the preliminary AI category distribution before completing the labels, so the annotation process was not fully blind. No independent second human coding or human inter-annotator reliability estimate is available.

## Reproduce the checks

Use Python 3.11 or newer. The analysis dependencies are pinned in `requirements-analysis.txt`.

```bash
python -m pip install -r requirements-analysis.txt
python scripts/verify_analysis.py

python -m pip install -e ".[test]"
python -m unittest discover -s tests -v
```

The verification script checks dataset/annotation alignment, the 24-cell design, dependency versions, response-length summaries, TF–IDF summaries, keyword-screen counts and the committed result tables. Passing these checks does not validate the study design or establish that the interpretations are correct.

## Scope and status

This is a single-model exploratory study using one prompt set, one scripted context and one inference configuration. The protocol and analysis plan were documented retrospectively; the study was not preregistered. The findings describe generated text under these conditions. They do not establish whether the model has or lacks subjective experience or consciousness.

Data collection and descriptive analysis are complete. The committed summaries were reproduced with the pinned package versions. A fresh clean-environment installation and rerun remains outstanding, as do an independent human review of the codebook, a decision about access to raw responses, and venue-specific manuscript preparation. See the [final research audit](docs/final_research_audit.md).

The manuscript is a working paper in preparation, not a peer-reviewed or published paper.

## Citation and licence

Until a stable release is assigned, cite the repository URL and access date. The repository licence applies to original project code and documentation; it does not change the terms of third-party models, papers or datasets.
