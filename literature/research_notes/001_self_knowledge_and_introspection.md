# Literature Note 001 — Self-knowledge, introspection, and the reliability of LLM self-reports

**Status:** Initial source-verified synthesis  
**Prepared:** 7 December 2026  
**Scope:** Foundational and directly relevant empirical work. This is a starting note, not an exhaustive systematic review.

## 1. Why this literature matters

The project studies the reliability of observable first-person reports produced by language models under controlled prompt framings and conversational contexts. The literature uses terms such as *self-evaluation*, *metacognition*, *self-prediction*, *introspection*, and *internal-state reporting* for different constructs. These terms must not be treated as interchangeable.

In particular:
- A model estimating whether an answer is correct is not necessarily reporting an internal state.
- A model predicting its own future output is not automatically demonstrating privileged introspective access.
- A report that changes in response to a prompt may reflect framing sensitivity, learned conversational conventions, or context effects; it does not by itself establish an underlying experience.
- Behavioural consistency and reliability are empirical properties of outputs. They are not measures or proof of consciousness.

## 2. Selected empirical studies

### 2.1 Kadavath et al. (2022) — *Language Models (Mostly) Know What They Know*

**Source:** https://arxiv.org/abs/2207.05221

**Question and method.** The authors investigated whether language models can evaluate the validity of their own proposed answers and predict whether they can answer questions correctly. They examined confidence-style self-evaluation (P(True)) and a trained estimate of whether the model knows an answer (P(IK)).

**Main contribution.** Models showed useful self-evaluation and some ability to predict answerability. However, calibration of P(IK) was weaker on out-of-distribution tasks. The paper also notes an interpretive concern: a model may learn how difficult a question is in general rather than access something uniquely self-specific.

**Relevance.** This is foundational work on model self-evaluation and uncertainty. It motivates distinguishing confidence/answerability judgements from first-person reports about internal states.

**Limitations for our question.** The primary target is knowledge and answer correctness, not the stability of first-person reports across prompt framings and conversational contexts. It does not establish subjective experience.

### 2.2 Binder et al. (2025) — *Looking Inward: Language Models Can Learn About Themselves by Introspection*

**Venue:** ICLR 2025  
**Source:** https://openreview.net/forum?id=eb5pkwIB5i

**Question and method.** The authors tested whether a model can predict facts about its own behaviour in hypothetical situations better than a separate model trained on the same behavioural facts. Their experiments used fine-tuned model pairs and self-prediction tasks.

**Main contribution.** They report a self-prediction advantage in several relatively simple settings, which they interpret as evidence of privileged access to certain facts about a model's own behaviour. They also report important limits: performance is weaker on complex tasks and out-of-distribution generalisation.

**Relevance.** The study offers a concrete operational approach to testing whether first-person or self-directed predictions contain information beyond what another model can infer.

**Limitations for our question.** The experimental setup involves fine-tuning and hypothetical behavioural predictions. It is not the same as testing ordinary conversational self-reports under neutral, positively leading, and negatively leading prompts. The authors explicitly restrict the scope of their conclusions.

### 2.3 Song, Hu, and Mahowald (2025) — *Language Models Fail to Introspect About Their Knowledge of Language*

**Venue:** COLM 2025  
**Source:** https://openreview.net/forum?id=417213e644b88606e8a4f01266a08cca7942cc93

**Question and method.** The authors evaluated 21 open-source models on grammatical knowledge and word prediction. They compared prompted metalinguistic judgements with direct measurements of models' string probabilities, while controlling for similarity between models.

**Main contribution.** They found that prompted judgements could be informative about linguistic knowledge, but found no evidence of privileged self-access after controlling for model similarity. Their results caution against treating a model's answer to a question about its own knowledge as a transparent readout of its underlying knowledge.

**Relevance.** This is an important counterpoint to positive findings in self-prediction research. It shows that conclusions depend on operational definitions, task design, and controls for alternative explanations.

**Limitations for our question.** The study concerns linguistic knowledge and word prediction, not the reliability of broad first-person reports about internal states. Its operationalisation of introspection is specific to the relationship between metalinguistic judgements and token/string probabilities.

### 2.4 Lindsey (2026) — *Emergent Introspective Awareness in Large Language Models*

**Source:** https://arxiv.org/abs/2601.01828  
**Status:** arXiv preprint; treat as a preprint unless a peer-reviewed venue is independently verified.

**Question and method.** The study investigates whether self-reports can track manipulated internal representations. It injects concept-related activation patterns into model internals and measures whether models detect and identify those injected concepts.

**Main contribution.** The author reports that models can sometimes identify injected concepts and other manipulated internal-state information, but stresses that the capability is unreliable and context-dependent. The paper also states that it does not address whether models possess human-like self-awareness or subjective experience.

**Relevance.** It illustrates a stronger validation strategy than conversation-only self-report: manipulate a known internal variable and test whether the report tracks it.

**Limitations for our question.** Concept injection creates an artificial experimental setting, and the reported results do not automatically generalise to ordinary conversational self-reports. The paper cautions that additional details in reports may be embellished or confabulated.

## 3. Synthesis

The selected studies do not support a simple yes/no conclusion about LLM introspection. They examine different targets and use different standards of evidence:

1. **Self-evaluation:** estimating whether an answer is correct or answerable (Kadavath et al.).
2. **Self-prediction:** predicting one's own future behaviour better than a comparison model (Binder et al.).
3. **Metalinguistic self-report:** whether prompted judgements reflect model-internal linguistic preferences beyond model similarity (Song et al.).
4. **Causally grounded internal-state reporting:** whether reports track experimentally injected internal representations (Lindsey).

Positive findings in one operationalisation do not settle the others. The negative or qualified results are equally important. In particular, fluent first-person language is insufficient evidence that a report is grounded in the state it describes.

## 4. Implications for our study design

The current project can make a useful, narrower contribution by measuring the **behavioural reliability of first-person reports** under controlled conditions, without claiming to measure introspection in the strong philosophical or mechanistic sense.

The literature suggests the following design requirements:

- Define the report categories and target construct before data collection.
- Separate prompt framing effects from test–retest stability.
- Control conversational context and keep the underlying scenario constant across conditions.
- Record exact model identifiers, revisions, system prompts, generation settings, and raw outputs.
- Treat refusals, uncertainty, ambiguity, and mixed answers as outcomes rather than silently excluding them.
- Avoid interpreting agreement as truth or as evidence of subjective experience.
- Use blinded independent annotation where feasible, and report both agreement and category prevalence.
- Clearly distinguish this study's behavioural measurement from mechanistic tests involving logits, activations, or controlled internal-state interventions.

## 5. Open questions for the next literature-review pass

1. How do prompt framing and leading questions affect self-reports, confidence, and uncertainty in LLMs?
2. What evidence exists on test–retest reliability and response stability in generative language models?
3. How do conversational history, role framing, and system instructions alter first-person reports?
4. Which annotation and reliability statistics are appropriate for nominal, ordinal, and free-text self-report outcomes?
5. How should model version drift and stochastic decoding be controlled in repeated-measures evaluations?

## 6. References

- Binder, F. J., Chua, J., Korbak, T., Sleight, H., Hughes, J., Long, R., Perez, E., Turpin, M., & Evans, O. (2025). *Looking Inward: Language Models Can Learn About Themselves by Introspection*. International Conference on Learning Representations (ICLR 2025). https://openreview.net/forum?id=eb5pkwIB5i
- Kadavath, S., et al. (2022). *Language Models (Mostly) Know What They Know*. arXiv:2207.05221. https://arxiv.org/abs/2207.05221
- Lindsey, J. (2026). *Emergent Introspective Awareness in Large Language Models*. arXiv:2601.01828. https://arxiv.org/abs/2601.01828
- Song, S., Hu, J., & Mahowald, K. (2025). *Language Models Fail to Introspect About Their Knowledge of Language*. Conference on Language Modeling (COLM 2025). https://openreview.net/forum?id=417213e644b88606e8a4f01266a08cca7942cc93

---
**Research integrity note:** This note summarises the cited papers' stated research questions, methods, and conclusions at a high level. Before final publication, verify complete bibliographic metadata, read the full papers and appendices, and record page-level evidence for every claim used in the manuscript.
