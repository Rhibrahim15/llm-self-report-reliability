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

| Field | Observed value |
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

A non-research programming prompt asked the model to explain a Python function simply and provide a short example. The model generated a coherent explanation and code example.

| Metric | Observed value |
|---|---:|
| Input tokens | 24 |
| Generated tokens | 120 |
| Generation time | 9.37 seconds |
| Observed throughput | 12.81 tokens/second |
| Peak allocated GPU memory reported | 7.53 GiB |

The generation reached the configured `max_new_tokens=120` limit. Therefore, the response was cut off at the output cap; this is not evidence of a model failure. This single-run throughput is not a stable benchmark.

### Six-generation technical repeatability check

A warm-up generation was run and excluded from the six measured generations. Three ordinary programming questions were each submitted twice using greedy decoding (`do_sample=False`) and a 160-new-token limit.

| Question | Run 1 | Run 2 | Exact output match |
|---|---:|---:|---|
| Python variable | Success, 160 tokens, 9.70 s | Success, 160 tokens, 9.62 s | True |
| Python list vs tuple | Success, 160 tokens, 9.70 s | Success, 160 tokens, 9.66 s | True |
| Python for loop | Success, 160 tokens, 9.72 s | Success, 160 tokens, 9.69 s | True |

Summary:
- Total measured generations: 6.
- Successful: 6.
- Failed: 0.
- All three repeated pairs produced exactly matching decoded outputs.
- Observed generation times ranged from 9.62 to 9.72 seconds.
- Approximate mean generation time: 9.68 seconds per 160-token output.
- Peak allocated GPU memory reported: 7.54 GiB.

All six runs generated exactly the configured 160-token maximum. Their responses may therefore have been truncated by the generation cap. The observed exact-match result applies only to these three prompts, this runtime, this model revision, and deterministic decoding settings. It is not a general estimate of model test–retest reliability and is not evidence about the study's self-report outcomes.

### 512-token completion-cap check

A longer non-study prompt requested a beginner-friendly explanation of Python functions, covering their purpose, parameters, and a complete example.

| Metric | Observed value |
|---|---:|
| Generated tokens | 512 |
| Maximum new tokens | 512 |
| Generation time | 30.97 seconds |
| Peak allocated GPU memory | 7.61 GiB |
| Reached token limit | True |

The decoded answer appeared coherent and included the requested topics and an example. However, generation reached exactly the 512-token cap. The screenshot does not establish whether the model would have generated additional text or naturally emitted its end-of-turn token. Therefore, this run is classified as **cap-limited / completion status unresolved**, not as a confirmed natural completion.

The measured time is approximately 16.5 generated tokens per second for this single run (512 / 30.97); this is an observed run-specific rate, not a general benchmark.

### 1,024-token natural-completion check

A longer non-study prompt requested a beginner-friendly explanation of Python functions, including purpose, parameters, return values, and a complete example with expected output. Generation used greedy decoding and a maximum of 1,024 new tokens. The screenshot output showed:

| Metric | Observed value |
|---|---:|
| Generated tokens | 723 |
| Maximum new tokens | 1,024 |
| Reached token limit | False |
| Ended with EOS token | True |
| Generation time | 44.85 seconds |
| Peak allocated GPU memory | 7.65 GiB |

The answer appeared coherent and covered the requested topics. Unlike the earlier capped runs, this generation stopped before the maximum and the final generated token matched the tokenizer's EOS token. This is evidence of natural termination for this particular run.

Approximate observed throughput was 16.12 tokens/second (723 / 44.85). This is a single-run observation, not a stable benchmark.

### Interpretation and limits

The Kaggle Tesla T4 successfully loaded the pinned Qwen3-4B-Instruct-2507 checkpoint in FP16, generated coherent non-study responses, and completed six further non-study generations without reported runtime failures. The three repeated prompt pairs yielded identical decoded outputs under greedy decoding.

The 512-token check was cap-limited. The subsequent 1,024-token check generated 723 tokens and ended with EOS before reaching the cap, demonstrating that the model can naturally terminate at least one response in this runtime. These observations establish basic inference feasibility and limited technical repeatability. They do not establish long-run stability, throughput under planned experimental prompt lengths, or suitability under all Kaggle session/quota conditions. No self-report research prompts were run and no pilot or confirmatory research data were collected.

GPU allocation and free memory are session-dependent. Record each new runtime separately. For reproducibility, preserve the exact model revision, tokenizer revision, library versions, dtype, context limit, generation settings, and hardware details.

### Next gate

1. Conduct a small multi-prompt technical check with varied prompt lengths and a sufficiently high output cap; record EOS/finish behaviour and any truncation.
2. Record prompt length, output length, elapsed time, peak allocated/reserved memory, and technical errors.
3. Decide and document the inference configuration before any pilot.
4. Keep any pilot data separate from confirmatory data. Do not start confirmatory collection until prompts, annotation procedure, exclusions, sample size, and analysis plan are frozen.

**Status:** Kaggle GPU and scaffold checks passed; pinned Qwen3-4B model loaded in FP16; first inference, six-generation non-study technical repeatability check, and one natural-completion check succeeded. Broader runtime reliability and research-pilot readiness remain untested.
