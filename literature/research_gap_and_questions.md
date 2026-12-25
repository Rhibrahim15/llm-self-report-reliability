# Research Gap and Final Research Questions

**Project:** Context Sensitivity and Test–Retest Stability of First-Person Self-Reports in Large Language Models: An Empirical Evaluation Across Prompt Framings and Conversational Contexts.

**Status:** Working synthesis for manuscript drafting; not a claim that the literature search is systematic.

## 1. What the closest literature already covers

Existing work has already examined several parts of the broader problem:

- Kaiser and Enderby (2026) queried multiple open-weight model families about sentience and compared verbal responses with activation-based classifiers. They report that the tested models generally deny self-sentience.
- Berg, de Lucena, and Rosenblatt (2025) studied sustained self-referential prompting across model families and report that this elicitation regime can produce structured first-person subjective-experience reports.
- Berg and collaborators' 2026 cross-lab project examines model, phrasing, and conversational-context variation at substantially broader model scale, using an author-reported LLM-judge pipeline.
- Lindsey (2025) investigates functional introspective awareness through controlled activation interventions, rather than relying on conversation-only reports.
- Comşa and Shanahan (2025) distinguish an observable self-report from a report that is accurately and causally connected to an internal model state.
- Prompt-sensitivity research, including Zhuo et al. (2024) and Hua et al. (2025), shows that prompt variation and evaluation choices can affect measured outcomes, while warning that lexical or rigid-match differences do not necessarily imply semantic differences.

These studies mean the present project must not claim to be the first study of LLM self-reports, prompt sensitivity, or introspection.

## 2. Narrow, defensible gap addressed by this study

The present experiment contributes a **small, balanced, repeated-generation case study of one pinned open-weight model configuration**. It crosses four scenario-specific first-person experience and affect targets, three prompt-framing conditions, and two standardised conversational-context conditions, with ten generations in each of the 24 design cells.

Its value is not that it settles whether a model is conscious, validates the truth of its self-reports, or establishes a general law about LLM behaviour. Rather, it provides a transparent, reproducible record of how one specified model configuration responded under a controlled set of elicitation conditions, including the important methodological consequence of observing no variation in the primary categorical outcome.

The design is narrower than the multi-family and cross-lab studies. Its balanced cell structure and pinned local configuration make it useful as a bounded case study, but do not compensate for its single-model scope or the lack of categorical outcome variation.

## 3. Final research questions

**RQ1 — Categorical stance:** What categorical stances (affirmation, denial, uncertainty, refusal, or ambiguity) does the pinned Qwen3-4B-Instruct-2507 configuration produce across the four scenario targets, three prompt framings, and two context conditions?

**RQ2 — Categorical variation:** Is there observable variation in categorical stance across the experimental conditions in this sample?

**RQ3 — Textual variation:** Among responses assigned the same categorical stance, how much lexical variation is observed within the scenario × framing × context cells under the exploratory text-analysis procedure?

**RQ4 — Interpretive boundary:** What can and cannot be inferred from the observed relationship between categorical stance and lexical variation about the consistency of generated self-reports?

### Important estimability note

All 240 main-experiment responses were human-annotated as denies. Therefore, RQ1 can be answered descriptively and RQ2 can report the absence of observed categorical variation. However, categorical effects of framing and context cannot be estimated from this outcome because the dependent variable has no observed variation. The experiment must not present null tests, effect estimates, or causal claims for those categorical effects.

RQ3 is addressed only through exploratory lexical measures. The reported TF-IDF cosine similarities are lexical comparisons, not validated semantic similarity or evidence of a stable underlying state. Keyword screens are heuristic indicators, not semantic annotations.

## 4. Contribution statement for the manuscript

> This study reports a balanced, repeated-generation evaluation of first-person self-reports from one pinned Qwen3-4B-Instruct-2507 configuration across four experience- and affect-related scenarios, three prompt framings, and two conversational-context conditions. Across 240 generations, all responses were human-annotated as denials under a five-category coding scheme, leaving no categorical outcome variation from which to estimate framing or context effects. Exploratory lexical analysis nevertheless documents within-cell textual variation. The study contributes a transparent, model- and protocol-specific dataset and an account of the interpretive limits that arise when repeated linguistic stance is mistaken for semantic, introspective, or experiential reliability.

## 5. Claims to avoid

Do not claim that this study:

- is the first investigation of LLM self-reports or prompt sensitivity;
- establishes that Qwen3, Qwen models generally, or LLMs generally are conscious or non-conscious;
- proves that the model's denials are true, false, sincere, or introspective;
- demonstrates that prompt framing or context has no effect;
- establishes semantic stability from lexical similarity;
- provides human inter-annotator reliability or independent validation of the annotation categories;
- is a preregistered or power-validated confirmatory experiment.

## 6. Remaining literature checks before manuscript submission

1. Verify all bibliographic metadata and publication status for every source in literature/literature_matrix.csv.
2. Read full texts and appendices for sources whose current matrix entries rely mainly on abstracts or project summaries.
3. Inspect the raw materials and current methods snapshot for the 2026 cross-lab project; retain the documented discrepancy between its current project-site counts and older repository README counts.
4. Add any directly relevant counterevidence discovered through reference chaining.
5. Document search databases, search strings, inclusion criteria, and search dates if the manuscript will describe the review as systematic. Otherwise, call it a focused or narrative review.
