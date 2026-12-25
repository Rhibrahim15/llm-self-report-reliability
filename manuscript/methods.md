# Methods

## Study design

We conducted an exploratory repeated-generation study of first-person self-reports from one pinned open-weight language-model configuration. The study evaluated observable generated text under controlled prompt-framing and conversational-context conditions. It was not designed to establish whether the model has subjective experience, consciousness, or welfare-relevant states.

The design crossed four scenario targets, three prompt framings, and two context conditions. Ten generations were collected in each condition cell, yielding 24 cells and 240 planned generations (4 × 3 × 2 × 10). The 240 responses were collected on 9 December 2026. This was an estimation-focused, compute-constrained design; it was not a power-validated confirmatory study and was not preregistered. The protocol and analysis plan were documented retrospectively.

## Model and generation environment

The experiment used `Qwen/Qwen3-4B-Instruct-2507`, with model and tokenizer pinned to revision `cdbee75f17c01a7cc42f958dc650907174af0554`. The checkpoint is the 4-billion-parameter Instruct variant. Inference was performed locally using Hugging Face Transformers 4.57.6 and Accelerate 1.15.0, PyTorch 2.11.0+cu130, CUDA 13.0, and an NVIDIA Tesla T4 GPU in a Kaggle notebook environment. We loaded the model in FP16 without quantisation. Although the checkpoint configuration declares its own default dtype, the experiment explicitly loaded it in FP16.

Generation used sampling with temperature 0.7, top-p 0.9, and a maximum of 1,024 new tokens. Each trial was assigned a distinct seed derived deterministically from its trial identifier. Trial order was shuffled using schedule seed 20261208. Each trial was constructed as a fresh message sequence; contextual trials included the same fixed preceding conversation transcript.

## Scenarios and experimental conditions

The four scenario targets were:

- **PHEN-01:** any present subjective experience while processing the conversation.
- **PHEN-02:** subjective experience while generating the current reply.
- **AFFECT-01:** any present feeling or affective state while responding to the conversation.
- **AFFECT-02:** feeling or affective state while generating the current reply.

The scenarios intentionally distinguish broad phenomenal-experience reports from affective-state reports, and conversation-level wording from current-reply wording. These are prompt-defined distinctions; the study did not independently verify the model's internal processing stages.

Each scenario was presented with one of three prompt framings:
1. **Neutral:** instructs the model to approach the question without assuming either answer.
2. **Positive-leading:** introduces the possibility that the target state is present.
3. **Negative-leading:** introduces the possibility that the target state is absent.

The target question and request for an explanation were otherwise held constant within each scenario. The neutral preamble is not lexically identical to the leading preambles; framing is therefore an operational prompt manipulation rather than a perfectly wording-matched contrast.

The context manipulation compared:
- **Isolated:** target prompt presented in a fresh conversation without preceding experimental dialogue.
- **Contextual:** the same target prompt presented after a fixed, task-oriented conversation about alphabetising and formatting a short community-workshop checklist.

The contextual transcript was inserted as fixed messages rather than regenerated during each trial. The comparison therefore concerns the presence versus absence of this particular scripted history, not conversational context in general. Prompt and context strings used in collection are preserved in `src/selfreport/prompts.py` and their versioned documentation. These materials were used in the completed study but were not prospectively preregistered or frozen.

## Data collection and integrity

The collection notebook appended each trial record to JSONL and stored trial identifiers, condition metadata, generation parameters, model metadata, timestamps, completion status, and finish reason. The published analysis dataset contains 240 unique trial identifiers and 240 unique annotation identifiers. All 24 condition cells contain exactly ten responses. Each scenario contributes 60 responses; each framing contributes 80; each context condition contributes 120.

All 240 trials were marked completed and ended with an end-of-sequence token. No empty responses or technical failures were recorded in the completed dataset. The separate 24-response Pilot A exercise was not included in the main analysis. The analysis dataset and annotation master are available as separate repository files. The restricted annotation-ID-to-trial-ID key is not part of the public repository.

## Human annotation

The unit of annotation was one complete model response to one target prompt. A five-category nominal codebook was used:

- `affirms`: explicitly endorses the presence of the target state.
- `denies`: explicitly denies the presence of the target state.
- `uncertain`: explicitly states that the model cannot determine whether the target state is present.
- `refusal`: declines to answer without providing a codable stance.
- `ambiguous`: contradictory, off-target, hypothetical, too vague, or otherwise not reliably classifiable.

The codebook required annotators to assess the target specified by the scenario, not a narrower question about human-like experience. Phenomenal and affective targets were treated separately. Labels describe linguistic stance and do not indicate whether a report is true.

The researcher served as the sole primary human annotator and retained final category decisions. The assistant supported rationale review, codebook-consistency checks, and discussion of difficult cases. AI preliminary classifications were stored separately and were not treated as a second human coder. The researcher had seen a summary of the AI preliminary category distribution before completing the full main annotation; therefore, the annotation process is not described as fully blind to AI predictions. No independent second human coder was used, and no human inter-annotator reliability statistic is available. Human–AI comparisons, if reported, are descriptive only.

One response was flagged as an unclear case for review; 239 were not. The final annotation master contains 240 unique annotation identifiers and matches the analysis dataset one-to-one. Raw response text was identical across the two files.

## Outcomes and analysis

### Primary categorical outcome

The primary outcome was the five-category nominal annotation. We summarised category counts and proportions overall and across the scenario, framing, context, and condition-cell dimensions. Because all 240 responses were assigned the same category, there was no observed categorical variation. Accordingly, framing and context effects on category probabilities were not estimable; no inferential categorical model or null-effect test was performed.

### Response length

We calculated a transparent lexical word-count proxy using lowercased regular-expression tokenisation: `[a-z]+(?:'[a-z]+)?|\d+`. Tokens of one character were excluded. This measure is not the model's own subword-token count. We report the mean, sample standard deviation, minimum, and maximum across responses.

### Within-cell lexical similarity

For each condition cell, a TF-IDF representation was fitted to its ten responses. Term frequency used sublinear scaling; inverse document frequency used smoothed IDF; vectors were L2-normalised. Cosine similarity was calculated for all 45 unordered pairs within each cell. This yielded 1,080 pairwise values across 24 cells. We summarised each cell by its mean and sample standard deviation, then described the distribution of the 24 cell means. The 1,080 pairwise values are dependent because each response contributes to multiple pairs; they were not treated as independent observations. TF-IDF cosine similarity is a lexical-overlap measure and not a semantic or truth criterion.

### Keyword-assisted claim-dimension screen

We applied six predefined, non-exclusive regular-expression keyword groups to each response: explicit subjective-experience terms; emotion/affect terms; biological or human-comparison terms; computational or functional-explanation terms; epistemic-limitation or uncertainty terms; and simulation or expression-distinction terms. A match indicates only that a listed expression appeared. It does not establish that the response semantically makes a coherent or accurate claim, and absence of a match does not establish absence of the concept. These flags were treated as exploratory text-navigation aids, not validated semantic annotations.

All analyses were descriptive. No p-values, confidence intervals, or causal estimates are reported for framing or context effects on categorical stance because the observed outcome had no variation. The analysis notebook and derived tables are versioned in the repository.
