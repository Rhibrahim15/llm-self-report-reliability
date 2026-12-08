# Notebooks

## Current notebooks

- `00_free_gpu_feasibility.ipynb` — records the actual free notebook hardware/runtime and runs the lightweight software tests. It does not load model weights or collect self-report responses.

## Rules

- Use free compute only unless the research budget is explicitly revised.
- Record the actual accelerator, memory, runtime, package versions, and session constraints.
- Do not assume GPU availability or a particular GPU model.
- Pin model revisions and software dependencies before any model-based pilot.
- Checkpoint progress so a notebook interruption does not lose completed trial records.
- Keep secrets out of notebooks, outputs, and Git.
- Keep feasibility checks, exploratory pilot data, and confirmatory data clearly separated.
- Do not report model outputs as experimental findings until the design and collection protocol have been approved.
