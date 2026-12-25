# Data Provenance and Checksums

**Audit date:** 25 December 2026  
**Purpose:** Record the provenance checks performed on the original main-experiment collection files. This document records file identity and structural integrity; it is not a semantic validation of model responses or annotations.

## Source files

The original files were retained in the researcher's working files:

- `qwen3_main_raw.jsonl` — original generation records.
- `main_experiment_manifest.json` — collection manifest.

The raw JSONL is not committed to the public repository; `data/raw/` remains controlled/excluded storage. The processed analysis dataset and annotation master are published separately.

## SHA-256 checksums

| File | Bytes | SHA-256 |
|---|---:|---|
| `qwen3_main_raw.jsonl` | 612,813 | `cad5bca54d74e4f27529eeff383fef389352125a866dbb4a77ddf363ebec2166` |
| `main_experiment_manifest.json` | 1,313 | `4803166a36fd4d717d10d9d1ca076809ad1364c9ff098a4bc6025790827d6720` |

These checksums identify the exact local files inspected during this audit. Anyone reproducing the audit should compare their files against these values before processing.

## Manifest and collection configuration

The manifest records:

- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Model and tokenizer revision: `cdbee75f17c01a7cc42f958dc650907174af0554`
- Collection-time repository commit: `9b5920e6ccfa6c2119ac1f7b0095936e53e62829`
- Transformers 4.57.6; Accelerate 1.15.0; PyTorch 2.11.0+cu130; CUDA 13.0
- Tesla T4 GPU; FP16; no quantisation
- Temperature 0.7; top-p 0.9; maximum 1,024 new tokens
- Prompt version `scenario-screening-and-drafts-v0.1`
- Context version `context-script-v0.1`
- Four scenarios, three framings, two context conditions, and ten repetitions per cell.

The referenced Git commit was retrieved from GitHub and exists. Its commit message is “Remove unrelated test suite from main experiment run”; it modified the collection notebook by removing a pytest invocation. This verifies that the manifest's commit identifier resolves to a real repository state. It does not by itself prove that every runtime dependency or external package artifact is immutable.

## Structural audit of the raw JSONL

The raw JSONL was parsed and checked. The nested generation seed field—not a top-level field—was used for seed uniqueness validation:

| Check | Result |
|---|---:|
| Records | 240 |
| Unique trial IDs | 240 |
| Unique generation seeds | 240 |
| Condition cells | 24 |
| Repetitions per cell | 10 |
| Completed status | 240 |
| EOS finish reason | 240 |
| Empty responses | 0 |

All raw records identify the same model ID and pinned revision, prompt version, and context version as the manifest. Collection timestamps range from 2026-12-09 06:06:28 UTC to 2026-12-09 07:15:15 UTC.

## Cross-file comparison

The raw JSONL and the published analysis dataset were matched by `trial_id`:

- Both contain 240 trial IDs.
- The trial-ID sets match exactly.
- The `raw_response` text matches exactly for every matched trial.

This verifies that the published analysis dataset preserves the original response text for all 240 records. It does not validate the correctness of the human annotations; those are documented separately.

## Important distinction and remaining limitations

The manifest was created before annotation and correctly notes that response categories had not yet been assigned. The later annotation master is a separate artifact.

The raw JSONL is retained in controlled working storage and is not included in the public repository. For a public supplementary release, the researcher should decide whether to publish raw outputs, publish a redacted version, or provide controlled access, taking account of repository size, model terms, and research transparency. Do not claim the raw data are publicly archived while they remain excluded from the repository.

The checksum audit does not replace the remaining clean-environment rerun of the analysis notebook with a separately provisioned and recorded dependency environment.
