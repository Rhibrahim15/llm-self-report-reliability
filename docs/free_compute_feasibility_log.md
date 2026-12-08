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

### Live VRAM snapshots

Initial PyTorch memory query:

| Field | Observed value |
|---|---:|
| Total VRAM | 14.56 GiB |
| Free VRAM | 14.46 GiB |
| Used VRAM | 0.10 GiB |

After the FP16 arithmetic check:

| Field | Observed value |
|---|---:|
| Free VRAM | 14.42 GiB |

These are point-in-time snapshots before loading a language model. Free memory can change between sessions and during inference.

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

### GPU precision smoke test

The user ran a small 512 × 512 FP16 matrix multiplication on the Tesla T4. It completed successfully.

| Check | Observed result |
|---|---|
| GPU | Tesla T4 |
| Compute capability | 7.5 |
| Native BF16 support (`including_emulation=False`) | False |
| FP16 matrix multiplication | Successful |
| Result shape | `torch.Size([512, 512])` |
| Result dtype | `torch.float16` |

This confirms that a small FP16 operation executes on the allocated GPU. It does not yet demonstrate that the full Qwen model can load or generate reliably. FP16 is the proposed first loading precision; full-model feasibility remains untested. The earlier generic BF16 capability check must not be interpreted as native BF16 hardware support.

### Interpretation and limits

This run establishes that the repository's current scaffold tests pass in a Kaggle GPU-enabled runtime, that the runtime exposes a Tesla T4 with CUDA, and that a small FP16 matrix operation succeeds.

It does **not** establish that any candidate language model can be loaded or run within GPU memory, session duration, or free-tier quotas. No model weights were downloaded or loaded, no inference was performed, and no pilot or confirmatory research data were collected.

The GPU and available quota are runtime allocations and may differ in later sessions. Record each new runtime separately rather than assuming this allocation is permanent.

### Next gate

Before any pilot generation:

1. Verify candidate model cards, immutable revisions, licences, and applicable usage terms.
2. Assess model loading requirements and precision/quantisation compatibility with this runtime.
3. Run a bounded, non-study inference-feasibility test.
4. Keep pilot outputs separate from confirmatory data; do not begin confirmatory collection until the protocol, prompts, annotation procedure, exclusions, and analysis plan are frozen.

**Status:** Hardware detection, VRAM snapshots, scaffold validation, and a small FP16 GPU operation passed; full model loading and inference feasibility remain untested.
