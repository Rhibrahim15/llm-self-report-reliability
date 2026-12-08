# Free Compute Feasibility Log

## Run 001 — Kaggle GPU, scaffold, model loading, and first inference

**Recorded date:** 2026-12-08  
**Environment:** Kaggle Notebook  
**Model:** `Qwen/Qwen3-4B-Instruct-2507`  
**Pinned revision:** `cdbee75f17c01a7cc42f958dc650907174af0554`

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
| GPU memory | 14.56 GiB |
| CUDA runtime | 13.0 |

### Pre-load memory snapshots

| Checkpoint | Free VRAM |
|---|---:|
| Initial GPU inspection | 14.46 GiB |
| After FP16 arithmetic smoke test | 14.42 GiB |
| Immediately before model loading | 14.42 GiB |

### Scaffold validation

The repository was cloned and the lightweight test suite was run:

```bash
python -m unittest discover -s tests -v
```

Observed result:
- 6 tests ran; all 6 passed.
- Runtime: 0.025 seconds.
- Process return code: 0.
- Final status: `OK`.

Coverage included candidate prompt-cell presence, separation of context and target prompt, technical-failure recording, batch checkpointing and skipped trials, duplicate trial-ID rejection, and preservation of raw response/messages.

### GPU precision smoke test

A 512 × 512 FP16 matrix multiplication completed successfully on the Tesla T4.

| Check | Observed result |
|---|---|
| Compute capability | 7.5 |
| Native BF16 support (`including_emulation=False`) | False |
| FP16 calculation | Successful |
| Result shape | `torch.Size([512, 512])` |
| Result dtype | `torch.float16` |

This supports FP16 as the first loading precision to test. The earlier generic BF16 check did not establish native BF16 hardware support.

### Model configuration and tokenizer

At the pinned revision, the configuration and tokenizer loaded successfully.

| Field | Observed result |
|---|---|
| Model type | `qwen3` |
| Architecture | `Qwen3ForCausalLM` |
| Layers | 36 |
| Hidden size | 2,560 |
| Attention heads | 32 |
| Maximum context in config | 262,144 |
| Tokenizer | `Qwen2Tokenizer` |
| Vocabulary size | 151,669 |
| Chat template | Available |

The model's maximum configured context is a capability, not the context length required for our experiment.

### Full model loading

The pinned model weights downloaded and loaded successfully in FP16.

| Field | Observed result |
|---|---|
| Downloaded weights reported | 7.01 GB |
| Reconstructed checkpoint size reported | 8.04 GB |
| Weight shards loaded | 398/398 |
| Reported load time | 49.37 seconds |
| Model class | `Qwen3ForCausalLM` |
| First parameter device | `cuda:0` |
| First parameter dtype | `torch.float16` |
| Model memory footprint | 7.49 GiB |
| CUDA allocated after loading | 7.50 GiB |
| CUDA reserved after loading | 7.52 GiB |
| Free VRAM after loading | 6.92 GiB |

The post-load diagnostic cell encountered an `AttributeError` when trying to read `model.hf_device_map`. The model itself had already loaded successfully; the diagnostic property was not exposed on this model object. A later inspection confirmed the model class, dtype, CUDA device, and memory footprint.

### First technical inference

A non-research programming prompt was sent to the loaded model: explain a Python function simply and give a short example. The model generated a coherent explanation and code example.

| Metric | Observed result |
|---|---:|
| Input tokens | 24 |
| Generated tokens | 120 |
| Generation time | 9.37 seconds |
| Observed throughput | 12.81 tokens/second |
| Peak allocated GPU memory reported | 7.53 GiB |

The generation reached the configured `max_new_tokens=120` limit. Therefore, the response was cut off at the output cap; this is not evidence of a model failure. The observed throughput is a single short-run measurement and must not be treated as a stable benchmark.

### Interpretation and limits

The Kaggle Tesla T4 successfully loaded the pinned Qwen3-4B-Instruct-2507 checkpoint in FP16 and generated a coherent response. This establishes basic end-to-end inference feasibility in this observed runtime.

It does not establish long-run stability, repeatability of generation, throughput under the planned experimental prompt lengths, or suitability under all Kaggle session/quota conditions. No self-report research prompts were run and no pilot or confirmatory research data were collected.

GPU allocation and free memory are session-dependent. Record each new runtime separately. For reproducibility, preserve the exact model revision, tokenizer revision, library versions, dtype, context limit, generation settings, and hardware details.

### Next gate

1. Run a small technical reliability check with repeated non-study prompts and record errors, timing, and memory.
2. Check generation behavior and stop conditions with a less restrictive output limit; do not interpret the initial 120-token truncation as a model defect.
3. Decide and document the inference configuration before any pilot.
4. Keep any pilot data separate from confirmatory data. Do not start confirmatory collection until prompts, annotation procedure, exclusions, sample size, and analysis plan are frozen.

**Status:** Kaggle GPU and scaffold checks passed; pinned Qwen3-4B model loaded in FP16; first non-study inference succeeded. Longer-run reliability and research-pilot readiness remain untested.
