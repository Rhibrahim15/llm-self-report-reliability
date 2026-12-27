# Final Research Audit

**Audit date:** 26 December 2026  
**Project:** The Reliability of AI Self-Reports  
**Working title:** *Repeated-Generation Variation in First-Person Self-Reports from a Pinned Language Model: An Exploratory Study of Prompt Framing and Conversational Context*

## Executive assessment

The completed study is a bounded exploratory case study of generated first-person reports from one pinned Qwen3 configuration. The 240-response dataset and its primary annotation records are internally aligned, and the published descriptive analyses were reproduced against the published CSVs using the exact package versions listed in `requirements-analysis.txt`. The study is suitable for continued manuscript development, but it is not a preregistered or power-validated confirmatory experiment, and it does not test whether the model is conscious or whether its reports are true.

## 1. Data integrity and design

- Model: `Qwen/Qwen3-4B-Instruct-2507`, revision `cdbee75f17c01a7cc42f958dc650907174af0554`.
- Design: four scenarios × three prompt framings × two context conditions × ten generations = 240 responses across 24 cells.
- All 240 trials completed; no empty responses or technical failures were recorded.
- The analysis dataset and annotation master each contain 240 unique annotation identifiers; their identifier sets match exactly, and response text matches across the two files.
- Each of the 24 cells contains ten responses.
- The separate 24-response pilot is not part of the main dataset.
- The restricted annotation-key file was not included in the public repository.

## 2. Prompt and protocol provenance

The collection code in `src/selfreport/prompts.py` matches the 12 scenario/framing prompt variants documented in `prompts/scenario_screening_and_drafts_v0.1.md`. The contextual message sequence in the collection code matches `prompts/context_script_v0.1.md`.

These materials document the prompts and context used in the completed collection, but they were not prospectively frozen or preregistered. The protocol and statistical analysis plan are retrospective records. The context manipulation is one specific scripted workshop-checklist conversation versus an isolated condition; it should not be generalised to conversational context as a whole.

## 3. Annotation integrity

- One human primary annotator completed the main labels using the five-category codebook.
- AI assistance was used for preliminary classification and rationale/codebook review. It was not a second human coder and must not be represented as independent human annotation.
- The researcher saw a summary of the AI preliminary category distribution before completing all primary labels. The annotation process must not be described as fully blind.
- There was no second human coder and no human inter-annotator reliability estimate.
- All 240 main responses were labelled `denies`; one response retained an unclear-case review flag. The flag is an audit note, not a separate category.
- The codebook and protocol disclose the AI-assisted workflow and the researcher's exposure to the preliminary distribution.

## 4. Analysis reproduction

The published analysis was rerun against the public analysis dataset and annotation master using Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, and scikit-learn 1.8.0. These match the versions pinned in `requirements-analysis.txt`.

The rerun reproduced the published values:

- 240 records, 240 unique trial IDs, 240 unique annotation IDs, 24 cells with ten responses each.
- Primary labels: 240 `denies`.
- Word count: mean 167.43; sample SD 71.72; median 142.50; Q1 115.25; Q3 207.25; range 58–435.
- Mean of the 24 cell-level mean TF-IDF cosine similarities: 0.459914; SD across cell means 0.034221; range 0.404719–0.545951.
- Keyword-screen counts: subjective-experience terms 237/240; emotion/affect 240/240; biological/human comparison 195/240; computational/functional explanation 231/240; epistemic limitation/uncertainty 1/240; simulation/expression distinction 131/240.

A separate fresh virtual environment could not install dependencies because the execution environment had no network/DNS access to the package index. Therefore, the calculations were reproduced in an environment already containing the exact pinned package versions, but a clean-environment installation and rerun remains pending. Do not claim that a fresh install was completed.

## 5. Interpretation boundaries

- All-denial labels mean no categorical variation was observed in this dataset. Categorical framing and context effects cannot be estimated from this outcome distribution.
- The constant label does not establish broad test–retest reliability, the truth of the denials, or the absence of subjective experience.
- TF-IDF cosine similarity is a lexical measure, not a semantic-equivalence or introspection measure. Pairwise scores within a cell are dependent.
- Keyword-assisted screens are literal lexical heuristics, not semantic annotations.
- The study covers one model revision, one local inference configuration, one prompt set, and one scripted context. It does not establish cross-model, cross-version, cross-lab, or deployment reproducibility.
- No p-values, causal effects, or consciousness conclusions should be added to the current results.

## 6. Literature and manuscript checks

The focused narrative review distinguishes direct self-report studies from functional-introspection work, consciousness-indicator frameworks, prompt-sensitivity and sycophancy research, and repeatability methods. Primary records were rechecked on 27 December 2026 for the principal cited sources. The review remains narrative and purposive, not systematic or exhaustive. The Berg cross-lab project is mutable and author-hosted, so its reported figures are dated and explicitly qualified.

The bibliography includes the closest empirical comparators and relevant methodological sources. Blandfort and Pawar (2026) is included as an adjacent preprint on behavioural self-prediction, not as a study of subjective-experience reports. Dubois et al. (2026) and Geng et al. (2025) are also preprints and are used only as methodological comparators for framing and context sensitivity.

## 7. Remaining work before submission

1. Run the notebook and analysis from a clean environment with dependencies installed from `requirements-analysis.txt`, preferably in a fresh Kaggle session or another network-enabled environment.
2. Obtain an independent human review of the codebook and a blinded sample (ideally all 240 responses if feasible) with disagreements recorded. This would be a new supplementary review, not retrospective inter-rater reliability for the original annotation process.
3. Decide whether to publish the raw response JSONL, provide a redacted release, or offer controlled access; currently only the processed analysis dataset and annotation master are public.
4. Run the corrected analysis in a fresh environment with pinned dependencies and archive the environment details and run log. The current rerun used an environment that already had the pinned versions; the Kaggle network failure prevented a fresh dependency installation.
5. Select a target venue and apply its article type, word limit, reference style, ethics, data availability, and code-submission requirements.
6. Preserve the retrospective/non-preregistered status, one-human-annotator limitation, and AI-assistance disclosure in any submitted version.

## Overall status

**Research data collection and exploratory analysis:** complete.  
**Descriptive analysis reproduction using pinned versions:** reproduced.  
**Fresh clean-environment installation/rerun:** pending due execution-environment network restriction.  
**Bibliographic source check:** principal primary records checked on 27 December 2026; live author-hosted project statistics are dated and qualified. The bibliography and integrated manuscript have been synchronized.
**Manuscript:** complete exploratory draft assembled and editorially revised; not yet submission-ready pending independent annotation review, data-availability decision, clean-environment rerun, and venue-specific preparation.
