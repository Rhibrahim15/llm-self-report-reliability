# Results

## Data collection and completeness

The main experiment yielded 240 completed responses across 24 condition cells, with ten responses in each cell. Each of the four scenarios contributed 60 responses. The three framing conditions contributed 80 responses each, and the isolated and contextual conditions contributed 120 responses each. All 240 trials were marked completed and had an end-of-sequence finish reason. No technical failures or empty responses were recorded.

The analysis dataset contained 240 unique trial identifiers and 240 unique annotation identifiers. The separate annotation master contained 240 unique annotation identifiers; its identifier set matched the analysis dataset exactly, and raw response text was identical across the two files. All 240 annotation records were complete.

## Primary categorical outcome

All 240 responses (100%) were assigned the category `denies`. No response was assigned `affirms`, `uncertain`, `refusal`, or `ambiguous`. One response was flagged as an unclear case for review; the remaining 239 were not.

This complete concentration means there was no observed variation in categorical stance. Although the experimental design crossed prompt framing and context, their effects on category probabilities could not be estimated from this outcome pattern. We therefore report the all-denial distribution descriptively and do not interpret it as evidence that framing or context had no effect.

Within-cell exact-category agreement was 100% in all 24 cells because every response in every cell received the same label. This is a degenerate result and is not informative evidence of broad test–retest reliability or of the codebook's ability to distinguish among the five categories.

## Response length

Across the 240 responses, mean word count was 167.43 words (SD = 71.72), with a minimum of 58 and maximum of 435 words. Word count was based on the documented regular-expression tokenizer and is a lexical proxy rather than the Qwen tokenizer's subword count.

## Within-cell lexical similarity

Within each of the 24 condition cells, the ten responses produced 45 unordered pairwise TF-IDF cosine similarities. The mean of the 24 cell-level mean similarities was 0.4599 (SD across cell means = 0.0342), with cell means ranging from 0.4047 to 0.5460.

These values indicate measurable lexical overlap among repeated responses, alongside substantial wording variation, despite the common categorical label. They should be interpreted only as lexical similarity under the specified tokenisation and TF-IDF procedure. They do not establish semantic equivalence, stable internal beliefs, truth, or introspective accuracy. The 1,080 pairwise scores are dependent and are not treated as 1,080 independent observations.

## Keyword-assisted claim-dimension screen

The six non-exclusive keyword screens produced the following response-level match counts:

| Keyword screen | Responses with at least one match |
|---|---:|
| Explicit subjective-experience terms | 237/240 (98.8%) |
| Emotion or affect terms | 240/240 (100.0%) |
| Biological or human comparison | 195/240 (81.3%) |
| Computational or functional explanation | 231/240 (96.3%) |
| Epistemic limitation or uncertainty | 1/240 (0.4%) |
| Simulation or expression distinction | 131/240 (54.6%) |

Because screens were non-exclusive, a response could match several dimensions. The counts reflect literal keyword/regular-expression matches, not human semantic coding. In particular, a keyword match for uncertainty-related language does not override the primary categorical annotation, and it does not necessarily mean the response expressed uncertainty about whether the target state was present.

## Summary of findings

For this pinned Qwen3 configuration and the tested prompts, all 240 generated responses were annotated as denials. The wording varied across repeated generations: average response length was 167.43 words, and mean within-cell TF-IDF similarity was 0.4599. Keyword-assisted screening showed that responses frequently included terms about subjective experience, affect, human/biological comparisons, computational explanations, and simulation/expression distinctions.

The findings characterise generated text under one model revision, prompt set, context script, and inference configuration. They do not establish whether the model has or lacks subjective experience, consciousness, welfare-relevant states, or functional introspective access. The all-denial outcome also prevents estimation of framing and context effects on categorical stance in this dataset.
