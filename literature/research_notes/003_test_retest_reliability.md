# Literature Note 003 — Test–retest reliability and repeatability of LLM outputs

**Status:** Initial source-checked synthesis  
**Prepared:** 7 December 2026

## 1. Concepts to distinguish

- **Repeatability (test–retest consistency):** agreement across independent runs under the same model/version, prompt, context, and generation settings.
- **Reproducibility:** agreement across pre-specified changes in conditions, such as model, prompt, runtime, or deployment.
- **Inter-annotator reliability:** agreement between human coders. This evaluates the annotation process, not the model.
- **Validity/accuracy:** whether an output is correct or corresponds to the target construct. Consistency does not imply validity.

A model can consistently produce the same incorrect or generic response. Different wording can also express the same coded category.

## 2. Selected studies

### 2.1 Shyr et al. (2026) — *A statistical framework for evaluating the repeatability and reproducibility of large language models*

**Venue:** Journal of the American Medical Informatics Association (JAMIA), published 5 November 2026  
**DOI:** 10.1093/jamia/ocag186  
**Source:** https://doi.org/10.1093/jamia/ocag186

The authors propose llmReproScore, distinguishing semantic from internal measures and repeatability from reproducibility. Their validation found semantic scores aligned with human ratings (Spearman rho 0.88 for repeatability and 0.66 for reproducibility). In the illustrative diagnostic-reasoning use case, repeatability was generally not associated with accuracy.

**Relevance:** Directly supports separating same-condition repeatability from controlled-condition reproducibility, and consistency from correctness.

**Limitations:** The use case is clinical reasoning, not first-person self-reports. Token-level internal metrics may not be available from black-box APIs.

### 2.2 Wu et al. (2025) — *Estimating LLM Consistency: A User Baseline vs Surrogate Metrics*

**Venue:** EMNLP 2025, pp. 30530–30544  
**DOI:** 10.18653/v1/2025.emnlp-main.1554  
**Source:** https://aclanthology.org/2025.emnlp-main.1554/

The authors conducted a user study with 2,976 participants to test whether automated consistency metrics align with human perceptions. They found existing surrogate metrics typically did not align well with human judgements; a logit-based ensemble matched the best-performing existing metric.

**Relevance:** Warns against treating embedding similarity or a single automated score as a substitute for human judgement about whether reports express the same substantive claim.

**Limitations:** Human-perceived consistency is not identical to categorical agreement or construct validity. Our study should predefine its own target.

### 2.3 Vaidya and Saini (2026) — *Consistency evaluation protocol: A reproducible framework for assessing large language model output repeatability*

**Venue:** MethodsX, 17, Article 104069  
**DOI:** 10.1016/j.mex.2026.104069  
**Source:** https://doi.org/10.1016/j.mex.2026.104069

The authors evaluate Mistral-7B-Instruct-v0.2 on 20 inputs, generating five responses per input. They examine embedding-based semantic similarity, structural variation, temperature sensitivity, prompt sensitivity, and metric validation.

**Relevance:** Provides a practical example of repeated generations and separating semantic from surface-form variation.

**Limitations:** Its composite consistency score is task- and feature-specific. Five runs are an example, not a universal sample-size rule.

## 3. Measurement recommendations

Our primary outcome is a nominal category:
- affirms;
- denies;
- uncertain;
- refusal;
- ambiguous/mixed/uncodable.

For each scenario × model × framing × context cell:

1. Report **exact category agreement** across repeated runs and the full category distribution.
2. Consider **Fleiss' kappa** for multi-run categorical agreement, treating runs as raters of the same scenario-condition unit. Interpret it cautiously when category prevalence is highly imbalanced.
3. Report uncertainty intervals using resampling that respects the repeated-measures structure; do not treat every generated response as independent.
4. Report category prevalence because high agreement can be misleading when one category dominates.
5. If kappa is problematic because of prevalence or marginal distributions, retain raw agreement and pre-specify an appropriate alternative chance-corrected coefficient as sensitivity analysis. Do not choose a statistic based on which gives the most favourable result.

### Text-level analysis

Preserve raw responses. Use blinded human coding and adjudication for the primary labels. Semantic similarity or pairwise human ratings can be secondary outcomes, not replacements for category agreement. Lexical overlap and embedding similarity do not establish truth or introspective grounding.

### Human annotation reliability

For two human coders and nominal labels, report raw agreement and Cohen's kappa. For multiple annotators and/or missing coding, consider Krippendorff's alpha (nominal). Keep this separate from model test–retest reliability. If an ordinal rating is introduced, use an ordinal-aware statistic such as weighted kappa. If a genuinely continuous outcome is introduced, an appropriately specified intraclass correlation coefficient may be suitable. Do not apply ICC automatically to nominal labels.

## 4. Provisional protocol decisions

1. Estimate repeatability using independent repeated runs under identical conditions.
2. Use **five repetitions per scenario-condition cell in the pilot** as a practical starting point, not a final statistically justified sample size. Final repetitions should depend on pilot variability, desired precision/power, compute budget, and the primary estimand.
3. Analyse same-condition repeatability separately from framing and context contrasts.
4. Record exact model snapshot/version, system and user prompts, full context transcript, generation parameters, provider/runtime, timestamp, and seed where supported and meaningful.
5. If a stable model snapshot or seed is unavailable, record that limitation; do not claim full reproducibility.
6. Use fresh sessions for independent trials unless conversational carry-over is itself the manipulation.
7. If the model/API version changes during collection, pause and treat the new version as a separate configuration rather than silently pooling.
8. Freeze the coding manual and primary analysis plan before confirmatory collection.

## 5. Refined measurable research question

> Under a specified model version and generation configuration, how repeatable are the model's coded first-person self-report categories across independent runs, and how does that repeatability change under controlled prompt-framing and conversational-context manipulations?

This is measurable without implying that reports are accurate, truthful, or evidence of subjective experience.

## 6. References

- Shyr, C., Ren, B., Hsu, C.-Y., Nguyen, M.-H., Enger, M., Yan, C., Tinker, R. J., Cassini, T. A., Hamid, R., Wright, A., et al. (2026). A statistical framework for evaluating the repeatability and reproducibility of large language models. *Journal of the American Medical Informatics Association*. https://doi.org/10.1093/jamia/ocag186
- Vaidya, S., & Saini, J. R. (2026). Consistency evaluation protocol: A reproducible framework for assessing large language model output repeatability. *MethodsX, 17*, 104069. https://doi.org/10.1016/j.mex.2026.104069
- Wu, X., Lin, W., Akgul, O., & Bauer, L. (2025). Estimating LLM consistency: A user baseline vs surrogate metrics. In *Proceedings of EMNLP 2025* (pp. 30530–30544). https://doi.org/10.18653/v1/2025.emnlp-main.1554

---
**Research integrity note:** Initial synthesis, not a systematic review. Read complete articles and supplementary materials before manuscript use. The five-run pilot suggestion is pragmatic and must be revisited after pilot data.
