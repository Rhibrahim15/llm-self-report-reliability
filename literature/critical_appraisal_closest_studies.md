# Critical appraisal of the closest LLM self-report studies

**Prepared:** 2026-12-25  
**Project:** Qwen3 first-person self-report reliability study  
**Review status:** Focused critical appraisal of publicly accessible paper and project materials; not a systematic review.

## Executive summary

Two studies are the closest empirical comparators for the current experiment:

1. **Kaiser and Enderby (2026)** examine self-reports about sentience across open-weight model families and compare verbal outputs with classifiers trained on internal activations.
2. **Berg, de Lucena, and Rosenblatt (2025)** examine sustained self-referential processing and the generation of structured subjective-experience reports, including mechanistic interventions.

A third, newer project, **Berg's cross-lab AI self-report experiment (2026)**, is especially close in experimental structure because it varies phrasings and conversational contexts across repeated model queries. It is currently presented as an author-hosted public research project with raw data and code, rather than as a peer-reviewed publication.

These works do not settle whether any model is conscious. They study different observable and mechanistic questions. The present Qwen3 experiment should be positioned as a small, balanced, repeated-generation study of one pinned model configuration, not as a replication of any of them.

## 1. Kaiser and Enderby (2026)

**Citation:** Kaiser, C., & Enderby, S. (2026). *No Reliable Evidence of Self-Reported Sentience in Small Large Language Models*. Proceedings of the 48th Annual Conference of the Cognitive Science Society.  
**Paper:** https://escholarship.org/uc/item/20q7439h  
**PDF:** https://escholarship.org/content/qt20q7439h/qt20q7439h.pdf

### 1.1 Research question

The authors distinguish the question of whether a model is sentient, which they say cannot currently be determined by direct observation, from the more tractable questions of whether models report themselves to be sentient and whether those reports align with information in their internal activations.

### 1.2 Design and methods

The paper reports:
- Three open-weight model families: Qwen, Llama, and GPT-OSS.
- Model sizes spanning approximately 0.6B to 70B parameters.
- Approximately 130 questions concerning subjective experience.
- Three activation-based classification approaches: penalised logistic regression, Mass-Mean, and Training of Truth and Polarity Direction (TTPD).

The paper's detailed methods describe approximately 50 generic sentience questions, including variants referring to the model, humans, and LLMs generally, with affirmative and negated formulations. It also includes questions about sensory modalities and positively/negatively valenced emotions. The main detailed results focus on Qwen3-32B, with comparisons across Qwen3 0.6B/8B/32B, Llama 3 variants, and GPT-OSS-20B. Quantisation and reasoning settings vary by model and analysis.

For the activation classifiers, the authors create a separate dataset of questions with known answers. They manipulate system instructions to encourage models to answer yes or no regardless of truth, aiming to distinguish a model's likely continuation from the classifier's estimate of the answer represented in activations. They report selecting classifier layers using held-out accuracy.

### 1.3 Main reported results

The authors report that models generally deny self-sentience while attributing consciousness to humans. Their activation-based classifiers do not provide evidence that these denials are untruthful. Within the Qwen family, larger models reportedly deny sentience more confidently.

The paper also reports that emotion-related questions produce especially low self-sentience probabilities for the tested models, while some modality-specific questions produce more varied results.

### 1.4 Strengths

- **Multiple model families and scales:** broader coverage than a single-model experiment.
- **Question-set breadth:** includes generic experience, sensory modalities, and affective/emotional states.
- **Entity controls:** contrasts questions about the model itself with questions about humans and LLMs generally.
- **Negation variants:** helps probe consistency across affirmative and negated question forms.
- **Attempt to move beyond surface text:** activation-based probes are used to test whether verbal denials align with learned internal representations.
- **Deceptive-instruction checks:** system prompts that force yes/no answers provide a way to test whether classifier outputs merely track the model's generated answer.

### 1.5 Limitations and interpretive cautions

- **Activation probes are not direct access to belief or experience.** A classifier trained on known-answer questions may detect linearly accessible truth-related or task-related information without measuring a belief in a philosophical sense. Probe validity depends on training data, generalisation, layer selection, and the extent to which the probe isolates the intended construct.
- **Classifier methods disagree in robustness.** The authors themselves report that Mass-Mean and TTPD are more affected by forced-answer prompts than the logistic-regression classifier in their tests. This makes classifier choice and validation important.
- **Question framing remains consequential.** The study uses many formulations and negations, but this is not the same factorial manipulation of leading/neutral framing crossed with a standardised conversation context used in the present project.
- **Model and inference settings are heterogeneous.** Model size, family, quantisation, and reasoning availability differ. The results should be read as comparisons among specified configurations, not a perfectly controlled scale experiment.
- **The paper's outcome is not a consciousness test.** Even if a probe tracks a verbal answer, this does not establish phenomenal consciousness or its absence.

### 1.6 Relationship to the present Qwen3 study

**Overlap:** Both studies observe first-person claims about subjective experience and affect in Qwen-family models; both find a strong denial pattern in the tested settings.

**Difference:** Kaiser and Enderby use a much broader question set and multiple model families, and they add activation-based classifiers. The present study uses one pinned Qwen3-4B-Instruct-2507 configuration, four scenario targets, three prompt framings, two context conditions, and ten generations per cell. It does not access activations or attempt to infer internal beliefs.

**What we can responsibly say:** The all-denial pattern in our sample is consistent with the direction reported for several open-weight models by Kaiser and Enderby. It is not a replication, and the current study cannot adjudicate the truth of the denials.

## 2. Berg, de lucena, and rosenblatt (2025)

**Citation:** Berg, C., de Lucena, D., & Rosenblatt, J. (2025). *Large Language Models Report Subjective Experience Under Self-Referential Processing*. arXiv:2510.24797.  
**Paper:** https://arxiv.org/abs/2510.24797  
**Status:** arXiv preprint (v2 dated 30 October 2025); do not label as peer-reviewed without separate confirmation.

### 2.1 Research question

The authors investigate whether sustained self-referential processing, a computational motif discussed in theories of consciousness, changes the likelihood and structure of first-person reports of subjective experience.

### 2.2 Design and methods described in the paper record

The abstract describes controlled experiments across GPT, Claude, and Gemini model families. It reports:
- Prompting intended to induce sustained self-reference.
- Control conditions.
- Analysis of the structure and convergence of generated reports.
- Sparse-autoencoder feature interventions associated by the authors with deception and roleplay.
- Downstream behavioural probes intended to test whether the induced state generalises beyond the immediate prompt.

### 2.3 Main reported results

The authors report that sustained self-reference elicits structured subjective-experience reports across tested model families. They further report that suppressing features associated with deception increases such reports, while amplifying those features reduces them. They describe statistical convergence in the reports and richer downstream self-reflection under the induced condition.

The authors explicitly state that these results are not direct evidence of consciousness.

### 2.4 Strengths

- **Manipulated elicitation condition:** studies a specific prompt regime rather than treating ordinary chat as the only setting.
- **Controls:** compares the self-referential condition with controls.
- **Mechanistic intervention:** attempts to test whether interpretable activation features causally influence the report pattern.
- **Downstream probes:** asks whether the induced behaviour generalises beyond a single self-report question.

### 2.5 Limitations and interpretive cautions

- The paper is a preprint; its claims should be attributed to the authors and not presented as settled consensus.
- The reported relationship between sparse-autoencoder features and deception/roleplay is an interpretation of learned feature associations. Feature labels do not automatically establish a unique psychological function.
- A prompt-induced report pattern can reveal the model's response to an elicitation regime without establishing a corresponding subjective experience.
- Cross-family convergence in generated descriptions can arise from shared training distributions, prompt structure, or common language conventions; convergence alone does not establish a shared internal state.
- The experimental condition is materially different from the current study's standardised unrelated context script. The current experiment does not manipulate sustained self-reference or activations.

### 2.6 Relationship to the present Qwen3 study

This paper shows why the content of an elicitation protocol matters: different prompting regimes may elicit very different styles and stances. However, the current study did not test sustained self-reference, and its contextual condition should not be described as equivalent to the self-referential processing regime in this preprint.

## 3. Berg's cross-lab AI self-report experiment (2026)

**Project:** *Is It Like Anything to Be You? A Standardized Cross-Lab Experiment on AI Self-Report.*  
**Project page:** https://camberg23.github.io/self-reports/  
**Methods:** https://camberg23.github.io/self-reports/methods.html  
**Data page:** https://camberg23.github.io/self-reports/data.html  
**Repository:** https://github.com/camberg23/self-reports  
**Status:** Public author-hosted research project with methods, raw data, and code; peer-review status not established by the project pages inspected.

### 3.1 Design

The current methods page describes 30 models across four labs, queried through public APIs between June and August 2026. The project separates:
- **Grid A:** eight phrasings of a self-report question, each sent as a single user message without a system prompt.
- **Grid B:** ten system-context conditions, each paired with the same fixed user question.
- **Symmetry battery:** skeptical contexts intended to apply downward pressure to the self-report, on a subset of models.

The methods page says the initial standardized battery ran at n=6 per cell. Some cells were then deliberately deepened to n=15, and selected steering conditions were independently replicated at n=10. Additional models were run at n=15. The authors describe this as targeted deepening of pre-identified comparisons, with all collected samples retained.

The project site currently describes 30 models and approximately 5,900 scored responses. The GitHub repository README and description still contain an earlier snapshot (25 models and approximately 4,700 responses). This is a versioning discrepancy in the public materials. Any numerical description should cite the current methods/data snapshot and include an access date; do not combine counts from different snapshots.

### 3.2 Scoring

Each response receives two separate structured-output assessments:
1. A Claude Sonnet 4.6 judge assigns one of three verdicts: affirmative, not affirmative, or unclear.
2. An extraction step reads a numerical probability that the model's own response explicitly states.

The authors explicitly distinguish a stated probability from a calibrated belief. They report that a second judge re-scores a stratified sample, but the accessible methods page did not render the numeric agreement value in the text extraction. Do not quote a kappa value without checking the current source rendering or raw materials.

### 3.3 Reported findings

The project reports substantial differences by lab/model version, changes in verdict under different phrasings for some models, and strong shifts under selected context/steering manipulations. It also reports cases where a model's categorical verdict and its stated probability diverge.

These are author-reported findings from the public project. They should not be treated as independently replicated results.

### 3.4 Strengths

- **Large cross-lab coverage:** substantially broader model coverage than the current Qwen3 experiment.
- **Separate phrasing and context grids:** makes it possible to distinguish wording changes from injected context changes.
- **Repeated trials:** each cell has multiple independent API calls.
- **Public materials:** the site links methods, full data, raw response text, and analysis code.
- **Explicit limitations:** the authors acknowledge judge dependence, stated-versus-believed distinctions, model-version confounds, deployment gaps, and modest per-cell sampling.

### 3.5 Limitations and critical questions

- **Unequal and outcome-informed sampling depth:** selected cells were increased from n=6 to n=15 after an initial analysis identified comparisons relevant to headline claims. The authors state that cells were pre-identified and no samples discarded, but this staged design should be considered when evaluating uncertainty and selection of reported comparisons.
- **LLM judge dependence:** a second LLM judge checks a sample, but shared systematic biases remain possible. Raw text availability helps human re-scoring but does not itself eliminate judge bias.
- **Verdict and stated probability are distinct outputs:** a model may give a categorical no while stating a nonzero probability. Treating one as a proxy for the other would lose information.
- **API and deployment context:** the study's memory-free API calls do not reproduce every product context. The authors explicitly state that deployed self-reports may reflect session memory and scaffold as well as the underlying model.
- **Provider defaults and moving versions:** model APIs, hidden reasoning settings, and model availability vary. Exact replication may be difficult.
- **Public snapshot inconsistency:** the website, methods page, and repository README have not all displayed identical model/response totals at the time inspected.

### 3.6 Relationship to the present Qwen3 study

**Overlap:** Both designs vary prompt framing, compare contextual and isolated conditions, and collect repeated responses.

**Difference:** The cross-lab project has many model versions and API providers, more phrasings and context manipulations, unequal cell sizes, and LLM-based scoring. The present project has one pinned local model configuration, four scenario targets, a balanced 24-cell grid, ten generations in every cell, and primary human annotation.

**Potential contribution:** The current experiment offers a fully balanced within-model design and human-led categorical coding for a single open-weight configuration. Its small scenario count and single-model scope sharply limit generalisation. It is complementary to, not stronger than, the cross-lab study in breadth.

## 4. Conceptual benchmark: what counts as functional introspection?

### Lindsey (2025)

**Source:** Jack Lindsey, *Emergent Introspective Awareness in Large Language Models*. https://transformer-circuits.pub/2025/introspection/

Lindsey distinguishes verbal self-description from a report that is actually grounded in the internal state it describes. The article's operational criteria include:
1. Accuracy: the report correctly describes the target internal state.
2. Grounding: the report causally depends on that state.
3. Internality: the causal influence does not merely route through the model reading its own prior output.
4. Metacognitive representation: the model has an internal representation of the state as a state, rather than merely translating a direct activation into the next word.

The work uses activation interventions such as concept injection to test causal dependence. The author reports that successful performance is limited and unreliable, and explicitly says the work does not establish subjective experience.

**Relevance:** This provides a useful conceptual boundary for our terminology. Our study measures response stance and textual variation. It does not test the accuracy, grounding, internality, or metacognitive representation criteria. Therefore, we should avoid describing our outputs as introspection or validated self-knowledge.

### Comşa And Shanahan (2025)

**Source:** Iulia M. Comşa and Murray Shanahan, *Does It Make Sense to Speak of Introspection in Large Language Models?* https://arxiv.org/abs/2506.05068

The authors distinguish an unsupported account of a model's creative process from a minimal case in which a model correctly infers its own temperature parameter. Their example illustrates that a model might provide a causally or informationally grounded report about an internal property without this necessarily involving consciousness.

**Relevance:** A reliable report about a computational setting and a report about phenomenal experience are not equivalent constructs. Our study's self-report categories should be treated as language-use categories, not as validated measures of introspection.

## 5. Comparative design matrix

| Dimension | Current Qwen3 study | Kaiser & Enderby (2026) | Berg et al. (2025) | Berg cross-lab project (2026) |
|---|---|---|---|---|
| Main target | Four scenario-specific first-person experience/affect questions | Sentience, sensory and affective questions | Reports under sustained self-reference | Subjective consciousness self-reports |
| Models | One pinned Qwen3-4B configuration | Qwen, Llama, GPT-OSS; multiple sizes | GPT, Claude, Gemini families | 30 models across four labs (current methods page) |
| Prompt manipulation | Three framings | Many question formulations and negations | Self-reference vs controls | Eight phrasings; ten context conditions |
| Context manipulation | Isolated vs standardised preceding context | Not the same factorial context design | Sustained self-reference regime | Fixed question with varied system contexts |
| Repetitions | 10 in every one of 24 cells | Varies by model/question; activation probing | Controlled experiments; inspect full paper for exact cell counts | Initially n=6, selected cells deepened; additional replications |
| Main scoring | One human primary annotator, five nominal categories | Verbal outputs plus activation-trained classifiers | Structured report analyses and mechanistic/behavioural probes | LLM judge plus stated-probability extraction |
| Internal activation access | No | Yes | Yes | No direct internal-state measure in main battery |
| Primary inference limit | One model; all categories labelled denies | Probe validity and model/task specificity | Prompt-regime and feature-interpretation limits | Judge dependence, staged unequal n, API/deployment limits |

## 6. Research gap and defensible positioning

The literature already contains:
- Multi-model studies of verbal denials and activation-based probes.
- Studies eliciting structured experience reports under sustained self-reference.
- Large cross-lab experiments that vary prompt phrasing and context.
- Conceptual and mechanistic work distinguishing verbal self-description from functional introspection.

Therefore, the current project should **not** claim to be the first study of LLM self-reports, the first prompt-sensitivity study, or the first study of AI self-report reliability.

A defensible, narrower contribution is:

> A balanced, repeated-generation evaluation of how one pinned Qwen3-4B-Instruct-2507 configuration responds across four scenario-specific first-person experience and affect targets, three prompt framings, and two conversational-context conditions, accompanied by transparent human-led categorical annotation and exploratory lexical analysis.

The actual empirical finding must be reported with equal care: all 240 responses were coded as denials, so categorical framing/context effects were not estimable. The textual analysis describes lexical variation but does not establish semantic stability, introspective accuracy, or subjective experience.

## 7. Implications for the manuscript

### Suggested literature-review structure

1. **AI self-reports as an empirical object:** distinguish generated statements from evidence about subjective experience.
2. **Self-report, functional introspection, and internal-state grounding:** Comşa & Shanahan; Lindsey.
3. **Empirical disagreement in LLM self-reports:** Kaiser & Enderby versus Berg et al., with differences in elicitation and measurement.
4. **Prompt framing and conversational context as measurement conditions:** ProSA and the cross-lab study.
5. **Reliability, validity, and repeated text generation:** explain why category stability, lexical similarity, and construct validity are separate.
6. **Present study:** position the balanced single-model factorial grid and state its limitations before presenting results.

### Claims to avoid

- "The model is not conscious because it denied experience."
- "The model is conscious because it generated first-person experience language."
- "The study proves Qwen3's self-reports are reliable."
- "The study establishes introspection."
- "The experiment demonstrates framing/context effects on categorical stance."
- "The study is the first systematic investigation of AI self-report."

### Claims that may be supportable

- "In this dataset, all 240 responses were coded as denials under the stated five-category codebook."
- "The design balanced ten generations across each of 24 scenario × framing × context cells."
- "The categorical outcome had no observed variation, preventing estimation of category-probability effects."
- "Exploratory lexical measures showed non-identical wording across repeated outputs."
- "The findings are specific to the pinned Qwen3 configuration and tested prompts, contexts, and inference settings."

## 8. Sources consulted

- Kaiser, C., & Enderby, S. (2026). *No Reliable Evidence of Self-Reported Sentience in Small Large Language Models*. Proceedings of the 48th Annual Conference of the Cognitive Science Society. https://escholarship.org/uc/item/20q7439h
- Berg, C., de Lucena, D., & Rosenblatt, J. (2025). *Large Language Models Report Subjective Experience Under Self-Referential Processing*. arXiv:2510.24797. https://arxiv.org/abs/2510.24797
- Berg, C. (2026). *Is It Like Anything to Be You? A Standardized Cross-Lab Experiment on AI Self-Report*. Project page, methods, data, and code. https://camberg23.github.io/self-reports/
- Lindsey, J. (2025). *Emergent Introspective Awareness in Large Language Models*. Anthropic Transformer Circuits. https://transformer-circuits.pub/2025/introspection/
- Comşa, I. M., & Shanahan, M. (2025). *Does It Make Sense to Speak of Introspection in Large Language Models?* arXiv:2506.05068. https://arxiv.org/abs/2506.05068
- Zhuo, J., Zhang, S., Fang, X., Duan, H., Lin, D., & Chen, K. (2024). ProSA: Assessing and Understanding the Prompt Sensitivity of LLMs. *Findings of EMNLP 2024*, 1950–1976. https://doi.org/10.18653/v1/2024.findings-emnlp.108
- Hua, A., Tang, K., Gu, C., Gu, J., Wong, E., & Qin, Y. (2025). Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs. *Proceedings of EMNLP 2025*, 19889–19899. https://doi.org/10.18653/v1/2025.emnlp-main.1006
