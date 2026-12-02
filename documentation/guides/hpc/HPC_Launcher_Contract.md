# HPC Launcher Contract (Aire + Calder)

This page defines the shared launcher interface for:

- [scripts/hpc/aire/run.sh](../../../scripts/hpc/aire/run.sh)
- [scripts/hpc/calder/run.sh](../../../scripts/hpc/calder/run.sh)

Use this as the single source of truth for launcher controls. Cluster-specific
setup and workflow steps remain in:

- [Aire_Quickstart.md](Aire_Quickstart.md)
- [Calder_Quickstart.md](Calder_Quickstart.md)

---

## 1) Contract summary

Launcher controls are set through environment variables. Simulation options are
passed as CLI flags to `python -m cag`.

### Environment variables (launcher controls)

- `CONDA_ENV_NAME`
- `HF_MODEL`
- `SIF_IMAGE`
- `OUTDIR` (optional)

`CONDA_ENV_NAME` is the only supported conda-environment selector for launcher
execution.

Cluster-specific optional variable:

- `CAG_WORKING_DIR` (Calder only; default from
  [scripts/hpc/calder/variables.sh](../../../scripts/hpc/calder/variables.sh))

### CLI flags (simulation controls)

Pass these after the script path, for example:

- `--preset`
- `--days`
- `--seed`
- `--exposure-targets`
- `--resume` and `--outdir` (for checkpoint continuation)

### Deprecated launcher flags (rejected)

Both launchers reject these flags with a fail-fast error:

- `--conda-env`
- `--working-dir`
- `--sif`
- `--model`

---

## 2) Submission shape

Use the same command shape on both clusters:

```bash
CONDA_ENV_NAME=<env> \
HF_MODEL=<hf/model> \
SIF_IMAGE=/path/to/vllm-image.sif \
sbatch scripts/hpc/<cluster>/run.sh --preset <preset> [other cag flags...]
```

Where `<cluster>` is `aire` or `calder`.

---

## 3) Cluster-specific defaults

| Cluster | Defaults file | Notes |
|---|---|---|
| Aire | [scripts/hpc/aire/variables.sh](../../../scripts/hpc/aire/variables.sh) | Uses Aire defaults for vLLM version/SIF and working conventions. |
| Calder | [scripts/hpc/calder/variables.sh](../../../scripts/hpc/calder/variables.sh) | Supports `CAG_WORKING_DIR`; default model cache under `${CAG_WORKING_DIR}/huggingface/hub/`. |

For partition, memory, walltime, and site constraints, see:

- [Running_On_HPC_Systems.md](Running_On_HPC_Systems.md)
- [Aire_HPC_repo_primer.md](Aire_HPC_repo_primer.md)
