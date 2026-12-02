# Aire runtime benchmarks for Climate-Action-GABM

This page records observed runtimes from completed Aire jobs so users can make
rough planning estimates. These are **observations**, not guarantees.

Queue wait time is excluded unless explicitly noted.

Launcher command shape follows
[HPC_Launcher_Contract.md](HPC_Launcher_Contract.md): launcher controls are
environment variables, while simulation controls are CLI flags after the script
path.

## How to read these numbers

- **Simulation time** is the model run only (from `run.log` timing block).
- **Total wall-clock** includes data load + simulation + artefact writes.
- **sim per agent-day** is reported by the runtime and is the best scaling
  guide for similar model/provider settings.

Estimator (from each run's own timing output):

```text
runtime ≈ (sim per agent-day) × N × D
```

where:
- `N` = number of agents
- `D` = number of simulated days **including Day 0 baseline** for package mode

## Observed runs

### 2026-12-01 — Aire smoke preset (Qwen3-14B via local vLLM)

- Cluster: Aire (`gpu` partition)
- Launcher: `scripts/hpc/aire/run.sh`
- Command:

```bash
CONDA_ENV_NAME=cag-aire \
SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
sbatch --export=ALL,HF_TOKEN,CONDA_ENV_NAME scripts/hpc/aire/run.sh --preset smoke
```

Timing excerpt from `run.log`:
- simulation: **1002.32s (16.7 min)**
- total wall-clock: **1008.01s (16.8 min)**
- sim per agent-day: **33.41s** (`n_agents=10 x n_days=3`)

Notes:
- This run used `--preset smoke` (`n_citizens=10`, `days=2`, package-mode Day 0
  baseline included in `n_days=3` timing line).
- First-run model/server warm-up can be slower than subsequent runs.

### 2026-12-01 — Aire canonical split50 (Qwen3-14B via local vLLM)

- Cluster: Aire (`gpu` partition)
- Launcher: `scripts/hpc/aire/run.sh`
- Command:

```bash
CONDA_ENV_NAME=cag-aire \
SIF_IMAGE=/mnt/scratch/$USER/gabm/vllm-openai_v0.11.0.sif \
sbatch --export=ALL,HF_TOKEN,CONDA_ENV_NAME --time=06:00:00 --mem=120G \
scripts/hpc/aire/run.sh --preset r14_canonical --exposure-targets split50
```

Timing excerpt from `run.log`:
- simulation: **11850.0s (197.5 min)**
- total wall-clock: **11856.05s (197.6 min)**
- sim per agent-day: **39.50s** (`n_agents=50 x n_days=6`)

Notes:
- Job state: `COMPLETED` (`ExitCode 0:0`), job id `9696190`.
- Run directory: `/mnt/scratch/$USER/cag/runs/run_9696190`
- Artefacts directory: `/mnt/scratch/$USER/cag/runs/run_9696190/20261201_221255`

## Benchmark entry template

Use this block to append future benchmark records in a consistent format.

```md
### YYYY-MM-DD — <run label> (<model/provider>)

- Cluster: Aire (`<partition>` partition)
- Launcher: `scripts/hpc/aire/run.sh`
- Command:

```bash
<submission command>
```

Timing excerpt from `run.log`:
- simulation: **<seconds>s (<minutes> min)**
- total wall-clock: **<seconds>s (<minutes> min)**
- sim per agent-day: **<seconds>s** (`n_agents=<N> x n_days=<D>`)

Notes:
- <configuration note: preset, n_citizens, days, exposure target, etc.>
- <caveat note: warm-up, cache miss/hit, queueing context, retries, etc.>
```
