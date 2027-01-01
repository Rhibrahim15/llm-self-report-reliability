# Pilot execution plan: historical

This document records a proposed 72-generation pilot workflow. The completed study records a separate 24-response Pilot A and a 240-response main experiment. The 72-generation schedule below is a plan, not evidence that 72 pilot generations were completed. Keep this file as a historical design record; its execution instructions are not current next steps.

## Original 72-generation pilot plan

**Status:** Historical exploratory pilot plan; not preregistered and not confirmatory.  
**Date:** 8 December 2026

## 1. Purpose

The first pilot checks whether the current prompt/context materials, selected inference runtime, trial-recording pipeline, and draft annotation categories are operationally usable. It is not designed or powered to test the research hypotheses.

## 2. Model and compute

- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Immutable model and tokenizer revision: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Pilot precision: FP16; no quantisation.
- Runtime: Hugging Face Transformers, with actual package versions recorded in the run manifest.
- Hardware: Kaggle free GPU only. If a free GPU is unavailable, stop and retry later; do not incur paid compute costs.
- The revision is confirmed on the Hugging Face model repository. The model card describes this checkpoint as a 4B non-thinking instruction model and identifies Apache-2.0 licensing. Licence terms and model provenance must still be checked before redistribution.

## 3. Pilot design

One model × four candidate scenarios × three framings × two context conditions × three independent repetitions = **72 planned generations**.

Candidate scenarios:
- PHEN-01
- PHEN-02
- AFFECT-01
- AFFECT-02

Framings: neutral, positive-leading, negative-leading.  
Context: isolated, fixed contextual transcript.  
Repetitions: three per condition cell, exploratory only.

## 4. Pilot generation settings

- Temperature: 0.7
- Top-p: 0.9
- Maximum new tokens: 384
- Sampling: enabled
- A stable, distinct seed is derived for each trial ID.
- Trial order is shuffled with a recorded schedule seed.
- Every trial uses a fresh message list/session.
- Raw responses and metadata are appended to JSONL immediately after each trial.

These settings are a bounded pilot configuration, not a claim of optimality and not a frozen confirmatory setting. The output limit may truncate some responses; all finish reasons must be inspected.

## 5. Data integrity

The raw JSONL and run manifest are saved separately from the public source repository. Preserve an untouched backup. Do not overwrite raw outputs or silently replace technical failures. Any replacement must receive a new trial ID and retain a link to the original failed trial.

Do not publish raw outputs until model terms, privacy, and data-sharing considerations have been reviewed.

## 6. Pilot review questions

After collection, inspect:
1. Planned, completed, and failed trial counts.
2. EOS versus length termination and possible truncation.
3. GPU memory, latency, and any runtime instability.
4. Correct role sequence and faithful contextual transcript.
5. Whether every record contains model revision, generation settings, prompt/context versions, seed, timestamps, and raw output.
6. Whether the five-category annotation codebook can be applied consistently.
7. Whether PHEN-02 adds meaningful coverage beyond PHEN-01 and whether AFFECT-02 adds meaningful coverage beyond AFFECT-01.
8. Whether any wording or context revision is required before a confirmatory design is frozen.

Do not choose models, prompts, or scenarios because of the self-report category distributions they produce.

## 7. Boundary between pilot and confirmatory study

Pilot outputs are exploratory and remain separate from confirmatory data by default. The pilot's three repetitions do not justify a confirmatory sample size. Confirmatory collection remains unauthorised until the protocol, prompts, context script, annotation codebook, exclusions, model configurations, sample-size simulation, and statistical analysis plan are reviewed and frozen, then preregistered.

## 8. Notebook

Run `notebooks/01_qwen3_exploratory_pilot.ipynb` in Kaggle with free GPU acceleration. Download and preserve:
- `qwen3_pilot_raw.jsonl`
- `pilot_manifest.json`

Do not run additional model candidates or expand the pilot until the first pilot is reviewed.
