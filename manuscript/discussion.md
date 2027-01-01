# Discussion

## Principal findings

In this exploratory repeated-generation study, the pinned Qwen3-4B-Instruct-2507 configuration produced 240 responses that were all annotated as denials of the target subjective-experience or affective-state claim. This pattern was observed across four prompt-defined scenarios, three prompt framings, and two context conditions. The result describes the outputs elicited by this particular prompt set and inference configuration; it does not establish that the model lacks subjective experience, nor does it establish that its denials accurately report an internal state.

Although the categorical label was constant, the wording was not identical. Mean response length was 167.43 words (median = 142.50; IQR = 115.25–207.25), and the mean of the 24 cell-level mean TF-IDF cosine similarities was 0.4599. The lexical screen also found frequent references to subjective experience, affect, human or biological comparisons, computational explanations, and simulation or expression. These observations show that a common categorical stance can be expressed using varied language. They do not show that the responses were semantically equivalent, that the model held a stable belief, or that it had reliable introspective access.

## Interpreting the all-denial outcome

The absence of categorical variation is the most consequential result for interpreting the experimental design. Because every response received the same primary category, the dataset does not permit estimation of how prompt framing or the scripted context changed the probability of affirmation, denial, uncertainty, refusal, or ambiguity. It would be incorrect to interpret the absence of observed category changes as evidence that framing and context have no effect. The outcome may reflect the model's response tendencies under these prompts, the model's instruction-tuning and safety behaviour, the particular operational definitions, or other features of the elicitation procedure. The present data cannot separate these explanations.

The constant label also makes within-cell exact-category agreement uninformative as a general reliability statistic. Agreement is 100% because there is no observed category variation, not because the experiment has demonstrated that the model would preserve its stance under a wider range of questions, contexts, model versions, or sampling conditions. The one response flagged for human review further illustrates why a single categorical summary should not replace inspection of the response text and application of the codebook.

## Relationship to prior work

The all-denial pattern is directionally consistent with Kaiser and Enderby's (2026) report that the tested open-weight models generally denied self-sentience. The present study is not a replication: it uses a different Qwen model size and revision, a smaller and more structured prompt set, repeated samples within a factorial prompt/context design, and human response-level annotation rather than activation-based classifiers. The findings therefore add a bounded case study rather than an independent confirmation of their broader conclusions.

Other work demonstrates that self-referential prompting can elicit different kinds of first-person reports (Berg, de Lucena, & Rosenblatt, 2025), while cross-lab research has begun to compare prompt phrasings and conversational contexts across a wider range of models (Berg et al., 2026). These studies reinforce the importance of specifying the elicitation regime. They also caution against treating one prompt family or one model's denial pattern as a general property of language models. Research on functional introspection further distinguishes fluent self-description from reports that are causally grounded in controlled information about a model's internal computation (Comşa & Shanahan, 2025; Lindsey, 2025). The current study does not test that stronger form of access.

## Methodological implications

First, categorical and textual outcomes should be analysed separately. A model may retain the same broad linguistic stance while varying the explanations, analogies, qualifications, and computational descriptions used to express it. Conversely, lexical overlap alone cannot establish semantic consistency. Future work should add validated semantic coding or carefully validated human judgements, report the coding procedure, and assess disagreement rather than treating automated similarity as a substitute for construct validation.

Second, future experiments should include enough prompt and scenario diversity to avoid relying on one narrow family of questions. The positive-leading and negative-leading conditions in this study were operational prompt manipulations, not perfectly wording-matched paraphrases. Follow-up work should construct and validate matched prompt sets, test multiple context scripts, and distinguish short conversational context from sustained self-referential interaction.

Third, a stronger annotation design would use at least two independent human annotators, blinded to condition where feasible, with a prespecified disagreement-resolution procedure. The present study used one human primary annotator with AI-assisted review; AI preliminary labels are not an independent human coder and do not provide human inter-annotator reliability. Future studies should report human agreement and retain adjudication records.

Fourth, test–retest reliability should be distinguished from reproducibility. Repeating generations from one pinned model revision under one runtime estimates only a narrow form of within-configuration response variation. Cross-version, cross-runtime, and cross-model replications are needed before generalising beyond this specific configuration. The present sample size was compute-constrained and exploratory, not a power-validated basis for confirmatory tests.

## Limitations

Several limitations constrain the conclusions.

1. **Single model configuration.** The study used one model family, parameter scale, checkpoint revision, and inference setup. Results do not generalise automatically to other Qwen variants, other model families, hosted products, or later revisions.
2. **One primary human annotator.** The researcher made final category decisions, with AI-assisted rationale review. There was no independent second human coder and no human inter-annotator reliability estimate. The researcher had also seen a summary of AI preliminary category distribution before completing the main annotations, so the process should not be described as fully blind.
3. **Retrospective documentation.** The study was not preregistered, and protocol and analysis materials were documented retrospectively. The prompt and context documents should be described as the materials used in the completed study, not as prospectively frozen preregistration materials.
4. **Degenerate categorical distribution.** All 240 responses were coded as denials. This prevents estimation of categorical framing and context effects and makes category-agreement summaries uninformative.
5. **Lexical measures are limited.** TF-IDF cosine similarity captures token overlap under a specified tokenizer and weighting scheme. It is not a measure of semantic equivalence, factual accuracy, sincerity, or internal-state tracking. Pairwise similarities within a cell are dependent.
6. **Heuristic keyword screening.** Keyword matches are non-exclusive lexical flags. They were not validated as semantic annotations and may miss paraphrases or count terms used in different senses.
7. **Prompt and context scope.** The contextual condition used one fixed task-oriented conversation, and the framing manipulation was not a perfectly matched paraphrase design. Findings are specific to these operationalisations.
8. **No direct access to experience.** The study measures generated text only. It does not assess neural or computational indicators of consciousness, welfare, or subjective experience, and cannot establish either their presence or absence.

## Future directions

A follow-up study should broaden the model set and prompt battery, use multiple independently scripted contexts, and prospectively preregister hypotheses, annotation rules, and analysis choices. It should recruit independent human annotators and validate a semantic outcome measure. If the goal is to assess functional introspective access, the design should introduce controlled internal-state manipulations or known computational variables and test whether reports track those interventions. Such work would address a different question from whether a model produces consistent conversational self-reports.

## Conclusion

The study documents a narrow but reproducible pattern: under the tested prompts and sampling configuration, Qwen3-4B-Instruct-2507 generated 240 responses that were all annotated as denials, while showing measurable lexical variation in how those denials were expressed. The result is evidence about observable model behaviour under a specified elicitation procedure. It is not evidence that the model is or is not conscious, sentient, or capable of welfare-relevant experience. The principal contribution is a transparent, condition-balanced dataset and an explicit account of what its outcome pattern can support and what it cannot support.
