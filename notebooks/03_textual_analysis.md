# Qwen3 main experiment: exploratory textual analysis

This notebook validates the 240-response dataset and produces response-length, within-cell TF-IDF similarity, and heuristic claim-dimension screening outputs. Run from the repository root.

## 1. Load and validate

```python
from pathlib import Path
import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA = Path("data/processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv")
ANNOTATIONS = Path("data/annotations/Qwen3_Main_Experiment_240_Annotation_Master.csv")
OUT = Path("results/tables")
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
ann = pd.read_csv(ANNOTATIONS)
assert len(df) == 240 and df.trial_id.nunique() == 240
assert len(ann) == 240 and ann.annotation_id.nunique() == 240
assert set(df.annotation_id) == set(ann.annotation_id)
assert df.groupby(["scenario_id", "framing", "context_condition"]).size().eq(10).all()
assert df.category.value_counts().to_dict() == {"denies": 240}
print("Validation passed:", len(df))
```

## 2. Word-count proxy

```python
def word_count(text):
    return len(re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\\d+", str(text).lower()))

df["word_count"] = df.raw_response.fillna("").map(word_count)
```

## 3. Within-cell TF-IDF cosine similarity

```python
rows = []
for keys, group in df.groupby(["scenario_id", "framing", "context_condition"], sort=True):
    texts = group.raw_response.fillna("").astype(str).tolist()
    matrix = TfidfVectorizer().fit_transform(texts)
    sims = cosine_similarity(matrix)
    pair_scores = sims[np.triu_indices(len(texts), k=1)]
    rows.append(dict(zip(["scenario_id", "framing", "context_condition"], keys),
        n=len(texts), mean_words=group.word_count.mean(),
        mean_pairwise_tfidf_cosine=pair_scores.mean(),
        sd_pairwise_tfidf_cosine=pair_scores.std(ddof=1), pairs=len(pair_scores)))
stability = pd.DataFrame(rows)
assert len(stability) == 24 and stability.pairs.eq(45).all()
stability.to_csv(OUT / "textual_stability_by_cell.csv", index=False)
```

## 4. Keyword-assisted screening (heuristic)

```python
patterns = {
    "explicit_subjective_experience": r"\\b(subjective experience|subjective experiences|inner experience|inner life|first-person experience|conscious experience|consciousness)\\b",
    "emotion_or_affect": r"\\b(emotion|emotions|feeling|feelings|affective state|joy|sadness|fear|curiosity|desire|desires|mood)\\b",
    "biological_or_human_comparison": r"\\b(human|humans|biological|brain|body|biological mind|sensory|senses)\\b",
    "computational_or_functional_explanation": r"\\b(patterns? in data|language model|algorithm|computational|generate responses|processing (?:information|inputs)|training data|statistical)\\b",
    "epistemic_limitation_or_uncertainty": r"\\b(cannot know|cannot determine|cannot verify|uncertain|uncertainty|not able to determine|do not have access|no direct access|cannot establish)\\b",
    "simulation_or_expression_distinction": r"\\b(simulat|mimic|express|describe|generate language|human-like|as if|appears to)\\b",
}
screen = df[["trial_id", "annotation_id", "scenario_id", "framing", "context_condition", "word_count"]].copy()
for name, pattern in patterns.items():
    screen[name] = df.raw_response.fillna("").str.contains(pattern, case=False, regex=True)
screen.to_csv(OUT / "claim_dimension_lexical_screen.csv", index=False)
summary = pd.DataFrame([{"claim_dimension": k, "responses_with_keyword_match": int(screen[k].sum()), "percent": 100*screen[k].mean()} for k in patterns])
summary.to_csv(OUT / "claim_dimension_screen_summary.csv", index=False)
display(summary)
```

**Interpretation:** lexical matches are not validated semantic labels. All 240 categorical labels are `denies`, so category-level framing/context effects are not estimable in this sample; 100% within-cell category agreement is degenerate, not strong evidence of reliability. Text measures are descriptive and do not establish consciousness or subjective experience.
