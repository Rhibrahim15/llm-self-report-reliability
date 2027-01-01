# Methodology and results audit: 25 december 2026

**Study:** Qwen3-4B-Instruct-2507, 240-generation main experiment  
**Audit status:** First-pass repository and source-code audit  
**Purpose:** Record traceability checks, inconsistencies, and required manuscript safeguards. This is an audit record, not a new analysis of raw generations.

## 1. materials inspected

- `configs/experiment.json`
- `src/selfreport/prompts.py`
- `prompts/scenario_screening_and_drafts_v0.1.md`
- `prompts/matched_prompt_drafts_v0.1.md`
- `prompts/context_script_v0.1.md`
- `notebooks/02_qwen3_main_experiment.ipynb`
- `notebooks/03_textual_analysis.ipynb`
- `docs/experimental_protocol.md` v0.3
- `docs/statistical_analysis_plan.md` v0.2
- `docs/annotation_guidelines.md` v0.3
- `docs/main_experiment_data_analysis_status.md`
- `results/reports/textual_consistency_and_variation.md`
- `results/reports/claim_dimension_lexical_screen.md`
- Root `README.md)

The official Hugging Face model card and the pinned revision's configuration were also checked. The model card describes Qwen3-4B-Instruct-2507 as a 4B non-thinking instruction model. The pinned config records BF16 as the checkpoint's declared dtype; the experiment explicitly loaded the weights in FP16 for the Tesla T4 run. This distinction should be retained in reporting.

## 2. traceability findings

### 2.1 model and runtime

The collection notebook specifies:
- Model ID: `Qwen/Qwen3-4B-Instruct-2507`
- Model and tokenizer revision: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Transformers runtime
- FP16 loading, no quantisation
- Temperature 0.7, top-p 0.9, maximum 1,024 new tokens, sampling enabled
- Tesla T4 / Kaggle GPU
- Ten repetitions in each of 24 cells
- Randomised trial order with schedule seed 20261208
- A distinct generation seed derived from each trial ID

The notebook writes a run manifest containing the repository commit, model revision, software versions, GPU details, prompt/context version identifiers, sampling settings, and completion counts. The original manifest and raw JSONL were located in controlled working storage and audited on 25 December 2026. Their SHA-256 checksums, structural checks, collection configuration, and cross-file response comparison are recorded in [Data Provenance and Checksums](data_provenance_and_checksums.md). The manifest's collection-time repository commit was retrieved from GitHub and confirmed to exist. The raw JSONL remains excluded from the public repository; do not describe it as publicly archived.

The model card's recommended sampling configuration is not identical to the experiment's settings. This is not an error: the experiment's top-p 0.9 is a documented study choice, not a claim that the official recommended defaults were used. Report the actual settings, not the model card's defaults.

### 2.2 prompt and context materials

The collection code imports:
- `PROMPT_VERSION = scenario-screening-and-drafts-v0.1`
- `CONTEXT_VERSION = context-script-v0.1`

The four prompt strings in `src/selfreport/prompts.py` match the four scenarios and three framings in `scenario_screening_and_drafts_v0.1.md`. The contextual message sequence in the code matches `context_script_v0.1.md`.

The separate `matched_prompt_drafts_v0.1.md` contains only PHEN-01 and AFFECT-01 and is not the four-scenario prompt source used by the collection code. It should not be cited as the full main-experiment prompt set.

**Documentation correction required:** The prompt and context documents still describe themselves as provisional and say no relevant data were collected. The code and collection notebook show that their version identifiers and wording were used by the main collection implementation. Their status should be updated to say *used in the completed study; documented retrospectively; not preregistered or prospectively frozen*. This must not be rewritten to imply preregistration or independent review that did not occur.

### 2.3 protocol version conflict

`docs/experimental_protocol.md` v0.3 and `docs/statistical_analysis_plan.md` v0.2 correctly describe the completed 240-generation exploratory study and its degenerate categorical outcome.

However, `docs/main_experiment_protocol.md` v1.0 is stale. It still refers to annotation guidelines v0.2, describes inferential contrasts and uncertainty intervals as planned analyses, and describes blinding as a prospective procedure. It should be explicitly marked superseded by protocol v0.3 and the retrospective SAP v0.2. Do not use v1.0 as the authoritative protocol in the manuscript.

### 2.4 annotation workflow

The v0.3 protocol, v0.3 codebook, and status report consistently state:
- One human primary annotator (the researcher) made final decisions.
- The assistant provided rationale review and codebook-consistency support.
- AI preliminary labels were stored separately and are not a second human coder.
- The researcher had seen a summary of AI preliminary category distribution before completing all main annotations.
- No independent second human coder or human inter-annotator reliability statistic is available.

The manuscript must not claim fully blind annotation, independent human replication, human inter-rater reliability, or Cohen's kappa/Krippendorff's alpha based on AI labels.

The codebook v0.3's header says it was ready to freeze *after researcher confirmation*. The final manuscript should describe the version actually applied and the retrospective documentation trail. Do not state that the codebook was prospectively frozen unless a dated record demonstrates this.

## 3. results traceability

The published analysis report and notebook agree on the principal reported descriptive results:
- 240 responses across 24 balanced condition cells.
- All 240 primary human labels are `denies`.
- 239 unclear-case flags are no; one is yes.
- Mean word count 167.43; SD 71.72; range 58–435.
- Equal-weight mean of the 24 cell-level mean TF-IDF cosine similarities 0.4599; SD across cell means 0.0342; range 0.4047–0.5460.
- Keyword-assisted matches: subjective-experience terms 237/240; emotion/affect 240/240; biological/human comparison 195/240; computational/functional explanation 231/240; epistemic limitation/uncertainty 1/240; simulation/expression distinction 131/240.

Interpretation constraints:
- All-denial labels mean there is no observed categorical variation; framing/context effects on categorical outcomes are not estimable.
- Within-cell exact-category agreement is 100% by construction and is not informative evidence of broad test–retest reliability.
- The 1,080 pairwise TF-IDF values are dependent; do not treat them as 1,080 independent observations.
- TF-IDF measures lexical overlap, not semantic equivalence.
- Keyword screens are heuristic matches, not validated semantic annotations.
- The six keyword dimensions are non-exclusive.
- The experiment is a single-model, single-revision, single-runtime case study; no cross-model or cross-laboratory reproducibility is assessed.
- No inference about consciousness, subjective experience, sincerity, truth, or welfare is supported.

## 4. analysis-code observations

The public textual-analysis notebook:
- Checks dataset size, unique IDs, annotation join keys, balanced cells, completed status, and all-denial category counts.
- Uses a documented regular-expression tokenizer with one-character tokens excluded.
- Fits TF-IDF separately within each cell, applies sublinear term frequency, and calculates 45 unordered cosine pairs per cell.
- Produces the published cell-level table and keyword-screen tables.

The notebook has no saved execution outputs. A corrected-code rerun against the published analysis dataset and annotation master is documented in Section 5 and reproduced the reported headline values exactly. This verifies the calculations against the current published CSVs, but it is not yet a clean-environment reproduction with a separately provisioned dependency set. The notebook does not itself generate the Markdown reports; those remain separate repository artifacts.

## 5. notebook defect found and corrected

A source inspection of notebook 03 found that the digit tokenizer and six keyword-screen regular expressions were double-escaped in the committed notebook source. In Python raw-string regexes, the doubled escapes caused the digit pattern and word-boundary patterns to match literal backslashes rather than the intended digit class and word boundaries. This meant the notebook, as committed before the correction, did not faithfully implement the documented tokenizer and keyword screens.

The notebook was corrected in commit `69f00041021195428186381bca1a4fbee5423a8e`. The corrected notebook was then rerun against the two published CSV files materialised from the user's Library. The independent rerun reproduced all reported headline values:

| Check | Rerun result |
|---|---:|
| Analysis dataset | 240 rows; 240 unique trial IDs |
| Annotation master | 240 rows; 240 unique annotation IDs |
| Annotation ID sets | Exact match |
| Raw response text across files | Exact match |
| Condition cells | 24, each with 10 records |
| Categories | 240 `denies` |
| Completion / finish reason | 240 completed / 240 EOS |
| Mean word count | 167.4333 |
| SD word count | 71.7236 |
| Word-count range | 58–435 |
| Mean of 24 cell-level mean TF-IDF scores | 0.459914 |
| SD across cell means | 0.034221 |
| Cell-mean TF-IDF range | 0.404719–0.545951 |
| Subjective-experience keyword matches | 237/240 |
| Emotion/affect keyword matches | 240/240 |
| Biological/human comparison matches | 195/240 |
| Computational/functional explanation matches | 231/240 |
| Epistemic limitation/uncertainty matches | 1/240 |
| Simulation/expression distinction matches | 131/240 |

The rerun therefore confirms that the published headline figures are reproducible from the corrected analysis code and current published data files. The pre-correction notebook source was defective, and the correction must remain visible in the repository history. The notebook is not yet a complete environment lockfile or fully automated manuscript build; a clean Kaggle/local rerun with recorded dependency versions remains advisable.

## 6. required corrections before manuscript submission

1. **Completed:** `scenario_screening_and_drafts_v0.1.md` and `context_script_v0.1.md` now state that they were used in the completed study, documented retrospectively, and not preregistered or prospectively frozen.
2. **Completed:** `docs/main_experiment_protocol.md` v1.0 is marked as a historical document superseded by protocol v0.3 and SAP v0.2.
3. **Completed for the working copies:** the original manifest and raw JSONL were found, checksummed, and structurally audited; the manifest's repository commit was verified. See [Data Provenance and Checksums](data_provenance_and_checksums.md). A public raw-data release or controlled-access decision remains open.
4. Still perform a clean-environment run with pinned dependency versions and archive the run log. The corrected-code rerun against the published CSVs reproduced the headline outputs exactly, but did not establish environment-level reproducibility.
5. **Checked:** The root README states that framing/context effects on category probabilities are not estimable from the all-denial outcome.
6. **Checked:** The Methods draft describes the study as exploratory, retrospective, not preregistered, and not power-validated.
7. **Checked:** The Results draft reports the categorical concentration first and treats lexical descriptions separately, without claiming semantic stability.

## 7. overall audit judgement

The main design, model identity, prompt-generation code, context script, sampling settings, annotation workflow, and descriptive analysis are substantially traceable in the repository. The notebook's regex defect has been corrected, and the headline outputs were independently rerun against the published CSVs with exact agreement. The central methodological limitation is not missing experimental factors; it is the absence of categorical outcome variation, which prevents the originally contemplated category-effect comparisons.

The main remaining reproducibility task is a clean-environment rerun with a recorded dependency set. The raw collection files have now been checksummed and structurally reconciled against the published analysis dataset. The most important documentation risk is inconsistent lifecycle status across older prompt/protocol documents. Correcting that history transparently, rather than retroactively portraying drafts as preregistered or prospectively frozen, is necessary for a credible Methods section.
