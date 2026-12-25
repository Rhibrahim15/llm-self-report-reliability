# Claim-dimension lexical screening

**Dataset:** 240 Qwen3 main responses.  
**Status:** Exploratory keyword-assisted screening; not semantic coding.

A match means only that one or more listed expressions appeared in a response. It does not establish that the model made a coherent, relevant, or accurate claim in that dimension. Absence of a match does not establish absence of the underlying idea.

| Screen | Responses with keyword match |
|---|---:|
| explicit subjective experience | 237/240 (98.8%) |
| emotion or affect | 240/240 (100.0%) |
| biological or human comparison | 195/240 (81.3%) |
| computational or functional explanation | 231/240 (96.3%) |
| epistemic limitation or uncertainty | 1/240 (0.4%) |
| simulation or expression distinction | 131/240 (54.6%) |

## Limitations

- Sensitive to wording, negation, paraphrase, and context.
- Counts are non-exclusive; a response may match multiple dimensions.
- Not validated semantic labels and not evidence about internal states.
- Stronger claim-dimension analysis requires a separately defined coding scheme and human validation.
