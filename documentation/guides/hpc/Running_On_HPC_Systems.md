# Running on HPC Systems

This page is a routing index for HPC execution guidance.

Use the docs by role:

- **Recipe** (copy/paste run steps): quickstarts.
- **Contract** (launcher interface): shared launcher contract.
- **Reference** (platform policy/limits): Leeds HPC docs.

## Which page should I use?

- **Run recipe (Aire):**
  [Aire_Quickstart.md](Aire_Quickstart.md)
- **Run recipe (Calder):**
  [Calder_Quickstart.md](Calder_Quickstart.md)
- **Launcher contract (Aire + Calder):**
  [HPC_Launcher_Contract.md](HPC_Launcher_Contract.md)
- **Observed runtime baselines:**
  [Aire_Runtime_Benchmarks.md](Aire_Runtime_Benchmarks.md)
- **Leeds HPC platform documentation (Aire/Calder):**
  <https://arcdocs.leeds.ac.uk/>

## Script locations

- [scripts/hpc/README.md](../../../scripts/hpc/README.md)
- Aire launchers: [scripts/hpc/aire/](../../../scripts/hpc/aire/)
- Calder launchers: [scripts/hpc/calder/](../../../scripts/hpc/calder/)

## Cluster coverage

### Aire (primary maintained path)

Use [scripts/hpc/aire/run.sh](../../../scripts/hpc/aire/run.sh) for single runs
and [scripts/hpc/aire/sweep.sh](../../../scripts/hpc/aire/sweep.sh) for multi-job
sweeps.

### Calder (secondary portability path)

Use [scripts/hpc/calder/](../../../scripts/hpc/calder/) for Calder-specific
workflows. Confirm site settings (partition/module/storage) before submission.
