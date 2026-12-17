# User Guide

## Table of Contents
- [Hosted Documentation](#hosted-documentation)
- [Getting Started](#getting-started)
- [Operator run ladder](#operator-run-ladder)
- [Run the Main Program](#run-the-main-program)
- [Advanced Guides](#advanced-guides)
- [Running on HPC (Aire/Calder)](#running-on-hpc-airecalder)
- [Troubleshooting](#troubleshooting)
- [Additional Resources](#additional-resources)


## Hosted Documentation

The published Sphinx site for the upstream repository is:
- <https://compolis.github.io/Climate-Action-GABM/>

If you are working from a fork, the same built documentation is served from:
- `https://<your-github-username>.github.io/<your-repository-name>/`

For example, a fork named `Climate-Action-GABM` under user `agdturner` is served at:
- <https://agdturner.github.io/Climate-Action-GABM/>


## Getting Started

### Prerequisites

You will either need a local installation of [Conda](https://conda.org/), or [Python](https://www.python.org/) at or above version 3.12. To check your default Python version run:

```bash
python3 --version
```

### Initial set up

There are two main ways: Using Conda, and using Python (venv + pip):

#### Using Conda
[Conda](https://conda.org/) is distributed with [Anaconda](https://www.anaconda.com/), [Miniconda](https://docs.conda.io/en/latest/miniconda.html), or [Miniforge](https://github.com/conda-forge/miniforge). Once Conda is installed, you can set up Climate-Action-GABM in a new environment called cag as follows:

```bash
conda create -n cag -y
conda activate cag
conda install python=3.12 -y
git clone https://github.com/compolis/Climate-Action-GABM.git
cd Climate-Action-GABM
pip install -r requirements.txt
```

You can then check all installed dependencies and create your own requirements file with:

```bash
conda list -e > requirements.txt
```


#### Using Python (venv + pip)

As an alternative to using Conda, you can create a new Python environment called cag-venv and install from the source files as follows:

```bash
python3 -m venv cag-venv
source cag-venv/bin/activate  # On Windows: gabm-venv\\Scripts\\activate
pip install --upgrade pip
git clone https://github.com/compolis/Climate-Action-GABM.git
cd Climate-Action-GABM
pip install -r requirements.txt
```

Once installed you can check installed dependencies and create a requirements file:

```bash
pip freeze > requirements.txt
```


#### Optional: LLM Server Setup

The default runtime path uses `provider=local`, which expects an
OpenAI-compatible local server at `http://localhost:8080/v1`.
If using Ollama, pass `--base-url http://127.0.0.1:11434/v1`.

To run simulations locally, start an OpenAI-compatible local LLM
server. To set one up, see
[Local_LLM_Setup_Guide.md](documentation/guides/Local_LLM_Setup_Guide.md).

Recommended default by environment:
- **Local laptop/workstation (single user):** **Ollama**
  (<https://github.com/ollama/ollama>)
- **HPC/shared GPU (multi-user throughput):** **vLLM**
  (<https://github.com/vllm-project/vllm>)

Both work with `provider=local` and a matching `--base-url`.

Typical profiles:
- Local: `--provider local --model qwen3:8b --base-url http://127.0.0.1:11434/v1`
- HPC: `--provider local --base-url http://localhost:8000/v1`


### Set up API keys

Create `data/api_key.csv` with your API keys. For all supported LLM providers (including PublicAI/Apertus), see [API_KEYS.md](API_KEYS.md) for up-to-date details and instructions.

## Operator run ladder

Use this sequence to get evidence quickly and avoid expensive failed local runs.

1. **Config canary (local, no provider calls):**
   - `PYTHONPATH=src python3 -m cag --preset smoke --dry-run`
2. **Short smoke run (local hosted-provider path preferred):**
   - use `--preset smoke` and verify output bundle/structure.
3. **Substantive experiments (HPC):**
   - run longer presets and sweeps on Aire first, then Calder as needed.

Start HPC work with:
- [Running_On_HPC_Systems.md](documentation/guides/hpc/Running_On_HPC_Systems.md) (routing/index)
- [Aire quickstart](documentation/guides/hpc/Aire_Quickstart.md) (recipe)
- [Calder quickstart](documentation/guides/hpc/Calder_Quickstart.md) (recipe)
- [HPC launcher contract](documentation/guides/hpc/HPC_Launcher_Contract.md) (contract)

Treat local long-duration local-LLM runs as optional diagnostics, not the
default path for producing research results.


## Run the Main Program

### Run from the command line

Validate configuration first (no provider calls):

```bash
PYTHONPATH=src python3 -m cag --preset smoke --dry-run
```

Expected result:
- The command exits successfully and prints resolved configuration JSON
  (including keys such as `days`, `k_peers_per_day`, and `n_citizens`).

Run the canonical baseline:

```bash
PYTHONPATH=src python3 -m cag \
  --preset r14_canonical \
  --exposure-targets split50 \
  --provider local \
  --model qwen3:8b \
  --base-url http://127.0.0.1:11434/v1 \
  --outdir "data/output/experiments/$(date +%Y%m%d_%H%M%S)_r14_canonical"
```

Expected result:
- A new run directory is created at the `--outdir` path you provide.
- The run writes CSV/JSON artefacts and plots for analysis.
- Exact files vary by configuration; see
  [Run_Output_Guide.md](documentation/guides/Run_Output_Guide.md) for the
  expected bundle.

If you see an error like:
`Local LLM server not reachable at http://localhost:8080/v1/models`,
start a local server first (see
[Local_LLM_Setup_Guide.md](documentation/guides/Local_LLM_Setup_Guide.md)), or
set a hosted provider explicitly with CLI flags and API keys.

Example (hosted OpenAI path):

```bash
PYTHONPATH=src python3 -m cag \
  --preset r14_canonical \
  --provider openai \
  --model gpt-4o-mini \
  --outdir "data/output/experiments/$(date +%Y%m%d_%H%M%S)_r14_openai"
```

### Run using the Makefile

From the repository root:

```bash
make run-local
```

This launches `python3 -m cag` with output rooted at
`data/output/experiments/`.

For direct CLI runs (without `make run-local`), include `--outdir` on any
non-inspection run.

### What to check after a run

1. Confirm a new timestamped folder exists under `data/output/experiments/`.
2. Open `config.json` in that run folder to verify the resolved settings used.
3. Review key outputs using
   [Run_Output_Guide.md](documentation/guides/Run_Output_Guide.md).

### Configure and interpret runs
Use [Simulation_Configuration_Guide.md](documentation/guides/Simulation_Configuration_Guide.md)
as the canonical source of truth for active configuration options and
interactions.

Use [Run_Output_Guide.md](documentation/guides/Run_Output_Guide.md) to inspect
generated CSV/JSON/plot artefacts and interpret run outcomes.

### Runtime expectations (rough guidance)

Wall-clock runtime depends heavily on provider latency, queueing/rate limits,
and whether responses are local or hosted.

Practical guidance:
- `--preset smoke --dry-run` is usually seconds (config only, no LLM calls).
- `--preset smoke` is the preferred first full execution check.
- `--preset r14_canonical` is substantially longer than smoke.

Use the run's own timing line (`sim per agent-day`) to estimate similar runs:
- runtime ≈ `sim_per_agent_day × n_citizens × (days + 1)`.
- `days + 1` includes Day 0 baseline survey.

For observed Aire baselines and estimator examples, see
[Aire_Runtime_Benchmarks.md](documentation/guides/hpc/Aire_Runtime_Benchmarks.md).

If you need fast iteration, validate changes with `--preset smoke` first, then
run `r14_canonical` once configuration is stable.

## Advanced Guides

- [Simulation_Configuration_Guide.md](documentation/guides/Simulation_Configuration_Guide.md) (canonical run-configuration reference)
- [Run_Output_Guide.md](documentation/guides/Run_Output_Guide.md)
- [Aire quickstart](documentation/guides/hpc/Aire_Quickstart.md) (recipe)
- [Calder quickstart](documentation/guides/hpc/Calder_Quickstart.md) (recipe)
- [HPC launcher contract](documentation/guides/hpc/HPC_Launcher_Contract.md) (contract)
- <https://arcdocs.leeds.ac.uk/> (platform reference)


## Running on HPC (Aire/Calder)

Start with [Running_On_HPC_Systems.md](documentation/guides/hpc/Running_On_HPC_Systems.md)
to choose the right cluster path and script set.

For University of Leeds HPC usage, use:
- [Aire quickstart](documentation/guides/hpc/Aire_Quickstart.md) (recipe) for zero-to-run setup
- [Calder quickstart](documentation/guides/hpc/Calder_Quickstart.md) (recipe) for Calder-specific setup and run commands
- [HPC launcher contract](documentation/guides/hpc/HPC_Launcher_Contract.md) (contract) for shared launcher controls vs simulation flags
- <https://arcdocs.leeds.ac.uk/> (platform reference) for site policies and constraints
- [Aire runtime benchmarks](documentation/guides/hpc/Aire_Runtime_Benchmarks.md) for observed timing baselines

Minimal pattern:
1. Prepare cluster storage and install dependencies.
2. Set launcher controls with environment variables (`CONDA_ENV_NAME`, `HF_MODEL`, `SIF_IMAGE`, optional `OUTDIR`).
3. Submit one run via the cluster launcher (`scripts/hpc/aire/run.sh` or `scripts/hpc/calder/run.sh`).
4. Pass simulation flags after the script path (for example `--preset`, `--days`, `--seed`).


## Troubleshooting
- Re-run the dry-run check:
  - `PYTHONPATH=src python3 -m cag --preset smoke --dry-run`
- Confirm Python and dependencies match this guide.
- For HPC failures, use the HPC guides above first.
- Check [reported issues](https://github.com/compolis/Climate-Action-GABM/issues)
  and [open a new issue](https://github.com/compolis/Climate-Action-GABM/issues/new/choose)
  if needed.


## Additional Resources
- [README.md](README.md)
- [DEV_GUIDE.md](DEV_GUIDE.md)
- [Simulation_Configuration_Guide.md](documentation/guides/Simulation_Configuration_Guide.md)
- [Run_Output_Guide.md](documentation/guides/Run_Output_Guide.md)
- [Sample output snapshots](documentation/examples/sample_outputs/README.md)
- [documentation/history/](documentation/history/)
