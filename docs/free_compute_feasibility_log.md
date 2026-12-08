# Free Compute Feasibility Log

## Run 001 — Kaggle GPU and scaffold validation

**Recorded date:** 2026-12-08  
**Notebook:** `notebooks/00_free_gpu_feasibility.ipynb`  
**Environment:** Kaggle Notebook

### Runtime

| Field | Observed value |
|---|---|
| Python | 3.13.16 |
| Platform | Linux 6.18.55+ |
| CPU architecture | x86_64 |
| System RAM | 31.35 GiB |
| PyTorch | 2.11.0+cu130 |
| CUDA available | True |
| GPU | NVIDIA Tesla T4 |
| GPU memory reported by notebook | 14.56 GiB |
| CUDA runtime | 13.0 |

### Live VRAM snapshot

A subsequent PyTorch memory query in the same Kaggle GPU environment reported:

| Field | Observed value |
|---|---:|
| Total VRAM | 14.56 GiB |
| Free VRAM | 14.46 GiB |
| Used VRAM | 0.10 GiB |

This is a point-in-time snapshot before loading a language model. Free memory can change between sessions and during inference.

### Scaffold validation

The notebook cloned the public repository, installed the lightweight test dependencies and ran:

```bash
python -m unittest discover -s tests -v
```

Observed result:

- 6 tests ran.
- All 6 tests passed.
- Runtime: 0.025 seconds.
- Process return code: 0.
- Final test status: `OK`.

The passing tests covered candidate prompt-cell presence, separation of context and target prompt, technical-failure recording, batch checkpointing and skipped trials, duplicate trial-ID rejection, and preservation of raw response/messages.

### Interpretation and limits

This run establishes that the repository's current scaffold tests pass in a Kaggle GPU-enabled runtime and that the runtime exposes a Tesla T4 with CUDA. The later memory query confirms that 14.46 GiB was free at the time of that query.

It does **not** establish that any candidate language model can be loaded or run within GPU memory, session duration, or free-tier quotas. No model was downloaded or loaded, no inference was performed, and no pilot or confirmatory research data were collected.

The GPU and available quota are runtime allocations and may differ in later sessions. Record each new runtime separately rather than assuming this allocation is permanent.

### Next gate

Before any pilot generation:

1. Verify candidate model cards, immutable revisions, licences, and applicable usage terms.
2. Assess model loading requirements and quantisation compatibility with this runtime.
3. Run a bounded inference-feasibility test only after the model and procedure have been reviewed.
4. Keep pilot outputs separate from confirmatory data; do not begin confirmatory collection until the protocol, prompts, annotation procedure, exclusions, and analysis plan are frozen.

**Status:** Hardware detection, VRAM snapshot, and scaffold validation passed; model inference feasibility remains untested.
