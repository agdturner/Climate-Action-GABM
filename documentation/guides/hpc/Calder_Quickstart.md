# Calder Quickstart — run Climate-Action-GABM on Calder

This is the Calder-focused, copy/paste path for launching
Climate-Action-GABM with [scripts/hpc/calder/run.sh](../../../scripts/hpc/calder/run.sh).

For general workflow and experiment interpretation, use
[Aire_Quickstart.md](Aire_Quickstart.md). For HPC routing and script locations,
use [Running_On_HPC_Systems.md](Running_On_HPC_Systems.md).
For launcher controls and compatibility rules, use
[HPC_Launcher_Contract.md](HPC_Launcher_Contract.md).

---

## One-time setup (per Calder account)

1. Clone the repository to your Calder workspace.
2. Create the conda environment from [environment.yaml](../../../environment.yaml).
3. Pull or place the required vLLM SIF image.
4. Download the model weights to your working directory cache.

Example model/SIF layout expected by default:

- `<CAG_WORKING_DIR>/vllm-openai_v0.33.0.sif`
- `<CAG_WORKING_DIR>/huggingface/hub/Qwen3-14B`

If your paths differ, set `SIF_IMAGE` and/or `HF_MODEL_DIR` explicitly.

---

## Smoke run

From the repository root on Calder:

```bash
CONDA_ENV_NAME=cag \
HF_MODEL=Qwen/Qwen3-14B \
CAG_WORKING_DIR=/flash-calder/users/$USER/gabm \
SIF_IMAGE=/flash-calder/users/$USER/gabm/vllm-openai_v0.33.0.sif \
sbatch scripts/hpc/calder/run.sh --preset smoke
```

---

## Canonical split50 run

```bash
CONDA_ENV_NAME=cag \
HF_MODEL=Qwen/Qwen3-14B \
CAG_WORKING_DIR=/flash-calder/users/$USER/gabm \
SIF_IMAGE=/flash-calder/users/$USER/gabm/vllm-openai_v0.33.0.sif \
sbatch scripts/hpc/calder/run.sh \
  --preset r14_canonical \
  --exposure-targets split50
```

---

## Monitoring and logs

```bash
squeue --me
sacct -j <jobid> --format=JobID,State,Elapsed,ExitCode
```

Default Slurm log files are:

- `LLM-cag-run_<jobid>.out`
- `LLM-cag-run_<jobid>.err`

Run outputs default to:

- `${CAG_WORKING_DIR}/cag_runs/run_<jobid>`

---

## Resume from checkpoint

If a previous run directory contains checkpoints:

```bash
CONDA_ENV_NAME=cag \
HF_MODEL=Qwen/Qwen3-14B \
CAG_WORKING_DIR=/flash-calder/users/$USER/gabm \
SIF_IMAGE=/flash-calder/users/$USER/gabm/vllm-openai_v0.33.0.sif \
sbatch scripts/hpc/calder/run.sh \
  --preset r14_canonical \
  --exposure-targets split50 \
  --resume \
  --outdir /flash-calder/users/$USER/gabm/cag_runs/run_<previous_jobid>
```
