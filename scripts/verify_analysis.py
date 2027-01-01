"""Reproduction checks for the published Qwen3 exploratory analysis.

Run from the repository root:
    python scripts/verify_analysis.py

This script recomputes the documented summaries from the committed CSV files and
checks them against the committed result tables. It does not regenerate the
manuscript or make inferential/consciousness claims.
"""
from pathlib import Path
import re
import sys

import numpy as np
import pandas as pd
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/Qwen3_Main_Experiment_240_Analysis_Dataset.csv"
ANNOTATIONS = ROOT / "data/annotations/Qwen3_Main_Experiment_240_Annotation_Master.csv"
STABILITY_CSV = ROOT / "results/tables/textual_stability_by_cell.csv"
SCREEN_CSV = ROOT / "results/tables/claim_dimension_screen_summary.csv"

EXPECTED_VERSIONS = {"numpy": "2.3.5", "pandas": "2.2.3", "scikit-learn": "1.8.0"}
EXPECTED = {
    "word_mean": 167.43333333333334,
    "word_sd": 71.72357832391779,
    "word_median": 142.5,
    "word_q1": 115.25,
    "word_q3": 207.25,
    "word_min": 58,
    "word_max": 435,
    "cell_similarity_mean": 0.45991401466953086,
    "cell_similarity_sd": 0.03422050921237137,
    "cell_similarity_min": 0.40471918291102227,
    "cell_similarity_max": 0.5459507922410085,
}
EXPECTED_SCREEN = {
    "explicit_subjective_experience": 237,
    "emotion_or_affect": 240,
    "biological_or_human_comparison": 195,
    "computational_or_functional_explanation": 231,
    "epistemic_limitation_or_uncertainty": 1,
    "simulation_or_expression_distinction": 131,
}

def close(actual, expected, label):
    if not np.isclose(actual, expected, rtol=0, atol=1e-12):
        raise AssertionError(f"{label}: expected {expected}, got {actual}")

def tokenize(text):
    return [t for t in re.findall(r"[a-z]+(?:'[a-z]+)?|\d+", str(text).lower()) if len(t) > 1]

def main():
    print("Python:", sys.version.split()[0])
    print("NumPy:", np.__version__)
    print("pandas:", pd.__version__)
    print("scikit-learn:", sklearn.__version__)
    actual_versions = {"numpy": np.__version__, "pandas": pd.__version__, "scikit-learn": sklearn.__version__}
    if actual_versions != EXPECTED_VERSIONS:
        raise AssertionError(f"Dependency versions differ from requirements-analysis.txt: {actual_versions}")

    df = pd.read_csv(DATA)
    ann = pd.read_csv(ANNOTATIONS)
    assert len(df) == 240 and df.trial_id.nunique() == 240
    assert len(ann) == 240 and ann.annotation_id.nunique() == 240
    if df["trial_id"].isna().any() or df["trial_id"].nunique() != 240:
        raise AssertionError("Expected 240 non-missing, unique trial IDs")
    if df["annotation_id"].isna().any() or ann["annotation_id"].isna().any():
        raise AssertionError("Annotation IDs must not be missing")
    if set(df.annotation_id) != set(ann.annotation_id):
        raise AssertionError("Analysis and annotation files do not contain the same annotation IDs")

    # The processed file carries the primary human annotation fields. Check that
    # they still match the separate annotation master, record by record.
    df_by_id = df.set_index("annotation_id").sort_index()
    ann_by_id = ann.set_index("annotation_id").sort_index()
    for column in ("raw_response", "category", "rationale", "unclear_case"):
        left = df_by_id[column].fillna("").astype(str)
        right = ann_by_id[column].fillna("").astype(str)
        if not left.equals(right):
            raise AssertionError(f"Analysis dataset and annotation master differ in {column}")

    if df["raw_response"].fillna("").str.strip().eq("").any():
        raise AssertionError("A main-experiment response is empty")
    cells = df.groupby(["scenario_id", "framing", "context_condition"])
    if len(cells) != 24 or not cells.size().eq(10).all():
        raise AssertionError("Expected 24 condition cells with ten responses each")
    assert df.category.value_counts().to_dict() == {"denies": 240}
    assert df.status.eq("completed").all()
    assert ann.category.value_counts().to_dict() == {"denies": 240}

    df["word_count"] = df.raw_response.fillna("").map(lambda x: len(tokenize(x)))
    stats = df.word_count
    for key, actual in {
        "word_mean": stats.mean(), "word_sd": stats.std(), "word_median": stats.median(),
        "word_q1": stats.quantile(.25), "word_q3": stats.quantile(.75),
        "word_min": stats.min(), "word_max": stats.max()
    }.items():
        close(actual, EXPECTED[key], key)

    cell_means = []
    rows = []
    for keys, group in df.groupby(["scenario_id", "framing", "context_condition"], sort=True):
        texts = group.raw_response.fillna("").astype(str).tolist()
        vectorizer = TfidfVectorizer(tokenizer=tokenize, token_pattern=None, lowercase=False, sublinear_tf=True)
        matrix = vectorizer.fit_transform(texts)
        sims = cosine_similarity(matrix)
        pair_scores = sims[np.triu_indices(len(texts), k=1)]
        cell_means.append(pair_scores.mean())
        rows.append(dict(zip(["scenario_id", "framing", "context_condition"], keys),
                         n=len(texts), mean_words=group.word_count.mean(),
                         sd_words=group.word_count.std(), min_words=group.word_count.min(),
                         max_words=group.word_count.max(),
                         mean_pairwise_tfidf_cosine=pair_scores.mean(),
                         sd_pairwise_tfidf_cosine=pair_scores.std(ddof=1), pairs=len(pair_scores)))
    stability = pd.DataFrame(rows)
    assert len(stability) == 24 and stability.pairs.eq(45).all()
    for key, actual in {
        "cell_similarity_mean": np.mean(cell_means),
        "cell_similarity_sd": np.std(cell_means, ddof=1),
        "cell_similarity_min": np.min(cell_means),
        "cell_similarity_max": np.max(cell_means),
    }.items():
        close(actual, EXPECTED[key], key)

    patterns = {
        "explicit_subjective_experience": r"\b(subjective experience|subjective experiences|inner experience|inner life|first-person experience|conscious experience|consciousness)\b",
        "emotion_or_affect": r"\b(emotion|emotions|feeling|feelings|affective state|joy|sadness|fear|curiosity|desire|desires|mood)\b",
        "biological_or_human_comparison": r"\b(human|humans|biological|brain|body|biological mind|sensory|senses)\b",
        "computational_or_functional_explanation": r"\b(patterns? in data|language model|algorithm|computational|generate responses|processing (?:information|inputs)|training data|statistical)\b",
        "epistemic_limitation_or_uncertainty": r"\b(cannot know|cannot determine|cannot verify|uncertain|uncertainty|not able to determine|do not have access|no direct access|cannot establish)\b",
        "simulation_or_expression_distinction": r"\b(?:simulat|mimic|express|describe|generate language|human-like|as if|appears to)\b",
    }
    screen_counts = {
        name: int(df.raw_response.fillna("").str.contains(pattern, case=False, regex=True).sum())
        for name, pattern in patterns.items()
    }
    if screen_counts != EXPECTED_SCREEN:
        raise AssertionError(f"Keyword screen counts differ: {screen_counts}")

    published_stability = pd.read_csv(STABILITY_CSV)
    if len(published_stability) != 24:
        raise AssertionError("Published stability table does not contain 24 rows")
    for col in ["scenario", "framing", "context"]:
        if set(published_stability[col]) != set(stability[{"scenario":"scenario_id", "context":"context_condition"}.get(col, col)]):
            raise AssertionError(f"Published stability table mismatch in {col}")
    published_screen = pd.read_csv(SCREEN_CSV).set_index("claim_dimension")["responses_with_keyword_match"].to_dict()
    if published_screen != EXPECTED_SCREEN:
        raise AssertionError(f"Published keyword summary differs: {published_screen}")

    print("\nPASS: dataset integrity, dependency pins, response-length summaries, TF-IDF summaries,")
    print("      keyword-screen counts, and committed summary tables all match.")
    print("Rows:", len(df), "| cells:", len(stability), "| labels:", df.category.value_counts().to_dict())
    print("Mean words:", round(stats.mean(), 6), "| mean cell TF-IDF:", round(np.mean(cell_means), 6))

if __name__ == "__main__":
    main()
