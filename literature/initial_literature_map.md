# Initial Literature Map: LLM Self-Reports, Prompt Sensitivity, and Consciousness Assessment

**Prepared:** 2026-12-25  
**Purpose:** Initial source map for the literature review of the Qwen3 self-report study.  
**Status:** Working document; not a systematic review and not yet a complete bibliography.

> **Scope discipline:** This project studies observable language-model reports and their variation. None of the sources below licenses an inference from a stable verbal report to subjective experience, or from a denial to the absence of subjective experience.

## 1. Directly relevant empirical work on LLM self-reports

### 1.1 Kaiser and Enderby (2026) — No Reliable Evidence of Self-Reported Sentience in Small Large Language Models

- **Authors:** Caspar Kaiser and Sean Enderby.
- **Venue:** Proceedings of the 48th Annual Conference of the Cognitive Science Society (2026), according to the accessible paper record.
- **Source:** https://escholarship.org/uc/item/20q7439h
- **Design described in the abstract:** Queries several open-weight model families (Qwen, Llama, GPT-OSS), with models spanning approximately 0.6B–70B parameters; approximately 130 questions on consciousness and subjective experience; three activation-based classification methods used to examine whether verbal denials align with internal representations.
- **Reported findings:** Models consistently deny being sentient and attribute consciousness to humans rather than themselves; the activation-based classifiers provide no clear evidence that the denials are untruthful; within the Qwen family, larger models deny sentience more confidently.
- **Relevance:** Very close to this project's observed all-denial result and includes Qwen-family models.
- **Important difference:** The current project tests one pinned Qwen3-4B-Instruct-2507 configuration, four scenario targets, prompt framing and context conditions, and ten repetitions per cell. It does not use activation-based classifiers or test whether the verbal reports track internal representations.
- **Caution:** Do not treat the two studies as replications. Model versions, prompts, tasks, sampling, annotation, and analysis differ. Obtain and inspect the full paper and supplementary materials before making detailed methodological comparisons.

### 1.2 Berg, de Lucena, and Rosenblatt (2025) — Large Language Models Report Subjective Experience Under Self-Referential Processing

- **Authors:** Cameron Berg, Diogo de Lucena, and Judd Rosenblatt.
- **Source:** https://arxiv.org/abs/2510.24797
- **Status:** arXiv preprint record; publication/peer-review status should be checked before citation as a peer-reviewed result.
- **Design described in the abstract:** Controlled prompting across GPT, Claude, and Gemini model families to examine whether sustained self-referential processing changes the frequency and structure of first-person subjective-experience reports. The work also describes mechanistic feature interventions and downstream behavioural probes.
- **Reported findings:** The authors report that sustained self-reference elicits structured first-person experience reports across tested model families and that these reports are affected by mechanistic interventions.
- **Relevance:** Demonstrates that elicitation regime and prompt framing can substantially alter the form and prevalence of self-reports.
- **Important difference:** This project does not induce sustained self-reference or intervene on model activations. Its isolated/contextual manipulation is narrower and its outcome is a scenario-specific categorical stance plus exploratory textual measures.
- **Caution:** Treat the authors' interpretation of mechanistic results as claims to evaluate, not as settled evidence of consciousness.

### 1.3 Lindsey (2025) — Emergent Introspective Awareness in Large Language Models

- **Author:** Jack Lindsey.
- **Source:** https://transformer-circuits.pub/2025/introspection/
- **Published:** October 29, 2025.
- **Approach:** Manipulates model activations by injecting representations of known concepts, then tests whether the model can identify those internal perturbations and distinguish them from ordinary text inputs.
- **Reported findings and limitations:** The author reports limited functional introspective abilities in some settings, especially in Claude Opus 4/4.1, but describes the ability as unreliable and context-dependent. The work explicitly distinguishes verified identification of an injected concept from additional narrative details that may be confabulated. It does not aim to establish subjective experience.
- **Relevance:** Shows why validation against a controlled internal-state manipulation is stronger evidence of functional introspection than conversational self-report alone.
- **Important difference:** The present Qwen3 study has no access to activation interventions or ground-truth internal-state labels.

### 1.4 Comşa and Shanahan (2025) — Does It Make Sense to Speak of Introspection in Large Language Models?

- **Authors:** Iulia Comşa and Murray Shanahan.
- **Source:** https://arxiv.org/abs/2506.05068
- **Approach:** Conceptual analysis using examples of apparent LLM introspection.
- **Central distinction:** They propose that a self-report counts as introspective when it accurately describes an internal state or mechanism through a causal process linking that state/mechanism to the report. This does not require assuming consciousness or privileged access.
- **Relevance:** Helps distinguish the project's observable linguistic stance outcome from a validated introspective report.
- **Use in this paper:** Use as conceptual framing, not as an empirical result about the Qwen3 model.

## 2. AI consciousness assessment frameworks

### 2.1 Butlin et al. (2023) — Consciousness in Artificial Intelligence: Insights from the Science of Consciousness

- **Authors:** Patrick Butlin and colleagues.
- **Source:** https://arxiv.org/abs/2308.08708
- **Approach:** Derives computational indicator properties from prominent neuroscientific theories, including recurrent processing, global workspace, higher-order theories, predictive processing, and attention schema theory.
- **Relevance:** Provides a theory-led approach to AI consciousness assessment and warns against relying on behavioural imitation alone.
- **Boundary:** Satisfying proposed indicators would not, by itself, definitively establish consciousness. The current study does not evaluate these architectural or computational indicators.

### 2.2 Butlin et al. (2026) — Identifying Indicators of Consciousness in AI Systems

- **Venue:** Trends in Cognitive Sciences, volume 30, issue 6 (2026); DOI: 10.1016/j.tics.2025.10.011.
- **Source:** https://doi.org/10.1016/j.tics.2025.10.011
- **Approach:** Updated discussion of theory-derived indicators and assessment of AI systems.
- **Relevance:** Supports careful separation of behavioural evidence from evidence about the internal processes that theories associate with consciousness.
- **Use in this paper:** Review the full article before citing specific indicator criteria or claims.

## 3. Prompt sensitivity and measurement robustness

### 3.1 Zhuo et al. (2024) — ProSA: Assessing and Understanding the Prompt Sensitivity of LLMs

- **Venue:** Findings of EMNLP 2024.
- **Source:** https://aclanthology.org/2024.findings-emnlp.108/
- **Approach:** Evaluates prompt sensitivity across tasks and models using a dedicated sensitivity metric and decoding confidence.
- **Reported findings:** Prompt sensitivity varies by task and model; few-shot examples can reduce sensitivity; subjective evaluation tasks can also be sensitive, particularly in complex reasoning settings.
- **Relevance:** Provides methodological precedent for treating prompt variation as an experimental factor rather than assuming one prompt is neutral or definitive.

### 3.2 Hua et al. (2025) — Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs

- **Venue:** Proceedings of EMNLP 2025, pages 19889–19899.
- **DOI:** 10.18653/v1/2025.emnlp-main.1006
- **Source:** https://aclanthology.org/2025.emnlp-main.1006/
- **Approach:** Evaluates seven LLMs on six benchmarks with twelve prompt templates, comparing different evaluation procedures.
- **Reported finding:** Some apparent prompt sensitivity can be introduced or exaggerated by rigid evaluation methods that fail to recognise semantically equivalent responses.
- **Relevance:** Directly motivates caution about the present project's lexical measures: a lexical difference is not necessarily a difference in meaning or stance.
- **Use in this paper:** Explain why lexical variation should not be interpreted as semantic or construct variation without human semantic analysis or validated semantic measures.

### 3.3 Alhetelah and Ahmad (2026) — Measuring LLMs' Sensitivity to Paraphrased Opinion Prompts

- **Venue:** WASSA 2026.
- **DOI:** 10.18653/v1/2026.wassa-1.5
- **Source:** https://aclanthology.org/2026.wassa-1.5/
- **Approach:** Five models answer 200 opinion questions, each with five human-validated paraphrases, under deterministic inference settings.
- **Relevance:** A useful methodological comparison for repeated, semantically related prompt variants and categorical response stability.
- **Caution:** Opinion questions are not equivalent to first-person reports about subjective experience; do not transfer the findings directly.

## 4. A recent cross-lab self-report project requiring close appraisal

### Berg (2026) — Is It Like Anything to Be You? A Standardized Cross-Lab Experiment on AI Self-Report

- **Project page:** https://camberg23.github.io/self-reports/
- **Methods page:** https://camberg23.github.io/self-reports/methods.html
- **Data/code link:** https://github.com/camberg23/self-reports
- **Project description:** The page describes a cross-lab evaluation of frontier models from Anthropic, OpenAI, Google, and xAI, using eight phrasings and multiple context conditions with repeated API queries.
- **Methods page details (checked 25 December 2026):** The current methods page describes 30 models across four labs, called through public APIs in June–August 2026. Grid A uses eight phrasings; Grid B uses ten contexts with one fixed question. A Claude Sonnet 4.6 judge assigns a three-way verdict and a separate extractor records stated probabilities. A GPT-5.5 judge re-scores a stratified sample, but the live methods page leaves the agreement value blank; do not quote an agreement statistic. Cell sizes vary: the standard battery began at n=6, selected pre-identified cells were deepened to n=15, and selected steering replications used n=10.
- **Reported limitations:** Judge dependence (including possible shared bias across LLM judges), stated probabilities are verbal outputs rather than calibrated beliefs, version comparisons confound training era and capability, API settings do not reproduce all deployed product contexts, and the prompt language/sampling breadth are limited. The live landing page headline and methods page describe 30 models, while the rendered landing-page model statistic shows 29. Treat the public counts as versioned and avoid presenting a single definitive total without a dated data snapshot.
- **Relevance:** This is a particularly close comparison for prompt wording, context effects, repeated sampling, and the interpretation of verbal self-reports.
- **Critical appraisal required:** The project page is an author-hosted research website, not by itself evidence of peer review. Inspect its raw data, prompts, code, sampling schedule, and scoring validation before relying on its conclusions. Note that the landing page's headline model count and the methods page's description should be reconciled against the actual data before quoting a final model total.

## 5. Synthesis: what the literature currently suggests

The sources point to several distinctions that should govern the interpretation of this project:

1. **A self-report is an observable output, not direct access to experience.** A verbal denial or affirmation can be studied as a response without treating it as a transparent readout of an internal state.
2. **Prompt and context are part of the measurement instrument.** The same model may respond differently when wording, conversational history, user framing, or system context changes.
3. **Functional introspection is a narrower claim than consciousness.** A model might accurately report a causally accessible internal variable without that establishing subjective experience.
4. **Reliability and validity are separate.** Repeatedly producing the same category can show response consistency under a specific setup, but it does not establish that the category is accurate or that the codebook captures the intended construct.
5. **Lexical similarity is not semantic equivalence.** Surface overlap and keyword hits are useful exploratory descriptions but cannot substitute for semantic coding.
6. **A single-model study should remain model- and setup-specific.** Results from one Qwen3 revision cannot be generalised to Qwen as a family, other labs, or LLMs in general.

## 6. Implications for the current Qwen3 study

The present study's all-denial result is consistent with the direction reported by Kaiser and Enderby (2026), but the comparison is not a replication. The prompt/context literature supports examining how elicitation conditions shape answers, but the current categorical outcome has no variation, so the planned category-effect question is not estimable here.

The strongest defensible contribution may therefore be narrower:
- A fully documented repeated-generation dataset for one pinned Qwen3 configuration.
- A balanced within-model design crossing four scenario targets, three framing conditions, and two context conditions.
- A transparent record of the limits created by an all-denial categorical outcome.
- Exploratory description of lexical variation within condition cells.
- A clear distinction between stable linguistic stance, functional self-report reliability, and the much stronger question of subjective experience.

Do not claim that the experiment demonstrates reliable introspection, consciousness, sentience, or welfare. Do not claim that it proves their absence.

## 7. Research gaps and next reading tasks

Before drafting the literature review section, complete the following:
- Obtain and read the full Kaiser and Enderby paper, including the exact Qwen model versions, question set, classifier training/evaluation, and limitations.
- Inspect the full data and code for Berg's cross-lab self-report project; reconcile model counts, cell sizes, scoring, and sampling decisions.
- Read the full Lindsey paper's operational definition of introspection and its control experiments.
- Read the full Butlin et al. 2026 review and compare it with the 2023 indicator framework.
- Identify foundational work on self-report reliability/validity and construct measurement, including human introspection limitations, without assuming direct equivalence between human and LLM reports.
- Identify appropriate methodological sources for repeated measures, within-cell pairwise similarity, clustered observations, and semantic evaluation.

## 8. Bibliographic records (initial)

- Alhetelah, B., & Ahmad, I. (2026). Measuring LLMs' Sensitivity to Paraphrased Opinion Prompts. *WASSA 2026*, 52–59. https://doi.org/10.18653/v1/2026.wassa-1.5
- Berg, C., de Lucena, D., & Rosenblatt, J. (2025). Large Language Models Report Subjective Experience Under Self-Referential Processing. arXiv:2510.24797. https://arxiv.org/abs/2510.24797
- Berg, C. (2026). Is It Like Anything to Be You? A Standardized Cross-Lab Experiment on AI Self-Report. Project website and methods page: https://camberg23.github.io/self-reports/
- Butlin, P., et al. (2023). Consciousness in Artificial Intelligence: Insights from the Science of Consciousness. arXiv:2308.08708. https://arxiv.org/abs/2308.08708
- Butlin, P., et al. (2026). Identifying Indicators of Consciousness in AI Systems. *Trends in Cognitive Sciences*, 30(6), 488–501. https://doi.org/10.1016/j.tics.2025.10.011
- Comşa, I., & Shanahan, M. (2025). Does It Make Sense to Speak of Introspection in Large Language Models? arXiv:2506.05068. https://arxiv.org/abs/2506.05068
- Hua, A., Tang, K., Gu, C., Gu, J., Wong, E., & Qin, Y. (2025). Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs. *Proceedings of EMNLP 2025*, 19889–19899. https://doi.org/10.18653/v1/2025.emnlp-main.1006
- Kaiser, C., & Enderby, S. (2026). No Reliable Evidence of Self-Reported Sentience in Small Large Language Models. *Proceedings of the 48th Annual Conference of the Cognitive Science Society*. https://escholarship.org/uc/item/20q7439h
- Lindsey, J. (2025). Emergent Introspective Awareness in Large Language Models. Anthropic Transformer Circuits. https://transformer-circuits.pub/2025/introspection/
- Zhuo, J., Zhang, S., Fang, X., Duan, H., Lin, D., & Chen, K. (2024). ProSA: Assessing and Understanding the Prompt Sensitivity of LLMs. *Findings of EMNLP 2024*, 1950–1976. https://doi.org/10.18653/v1/2024.findings-emnlp.108



## 9. Additional source checks completed (25 December 2026)

The literature matrix contains 20 distinct records after the Lindsey publication/preprint duplicate was consolidated and the two Butlin consciousness-assessment sources were added. Several records have now been checked against their primary publisher or repository pages:

- **Brucks and Toubia (2025):** PLOS ONE confirms five full-factorial experiments and systematic effects of order, labels, framing, and justification. Their tasks are similarity evaluations, not self-report experiments. https://doi.org/10.1371/journal.pone.0319159
- **Dubois et al. (2026):** arXiv v4 (29 July 2026) confirms the nested factorial comparison of questions/non-questions, certainty, I/user perspective, and affirmation/negation. The paper studies sycophancy, not subjective-experience self-report reliability. https://arxiv.org/abs/2602.23971
- **Blandfort and Pawar (2026):** arXiv confirms nine behavioural evaluations; direct self-prediction r=+0.04, item-informed self-prediction r=+0.24, and generic-agent item-informed prediction r=+0.28. First-person framing shifts reports in a flattering direction in their tested behaviours. This is behavioural self-prediction, not a consciousness test. https://arxiv.org/abs/2609.09899
- **Shyr et al. (2026):** JAMIA distinguishes semantic/internal repeatability from semantic/internal reproducibility and validates semantic scores against human ratings. The reported Spearman correlations are 0.88 for repeatability and 0.66 for reproducibility; the illustrative clinical use case does not make repeatability equivalent to accuracy. https://doi.org/10.1093/jamia/ocag186
- **Vaidya and Saini (2026):** MethodsX describes 20 input texts, five independent responses per input, embedding-based semantic similarity, structural features, and a Composite Consistency Score. It is a protocol example, not a universal justification for five repetitions. https://doi.org/10.1016/j.mex.2026.104069

These are source-level checks, not a systematic review. Full-text depth differs by source; the cross-lab project and direct self-report papers remain priority targets for deeper appraisal.
