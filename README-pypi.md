<!-- Badges -->
<p align="left">
  <a href="https://github.com/compolis/Climate-Action-GABM/blob/main/LICENSE" title="License">
    <img src="https://img.shields.io/github/license/compolis/Climate-Action-GABM" alt="License" />
  </a>
  <a href="https://www.python.org/downloads/release/python-31212/" title="Python Version">
    <img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python Version" />
  </a>
  <a href="https://compolis.github.io/Climate-Action-GABM/" title="Documentation">
    <img src="https://img.shields.io/badge/docs-Sphinx-green" alt="Documentation" />
  </a>
</p>

**Climate-Action-GABM** is built on the [GABM](https://github.com/compolis/GABM/) framework. It was developed to explore contemporary UK climate-policy opinion dynamics. The models simulate opinions about 6 stated policies on renewable energy, fossil-fuel extraction, fossil-fuelled cars, green housing, carbon taxation, and climate compensation. The models have two competing committed minorities that have fixed and opposing views about the stated policies, and a relatively large majority comprising individuals that may change their opinions about the stated policies.

The models initialise individual agents based on **survey data**. Each individual agent gets a **persona** derived from the survey data. Each persona is sent in a prompt to a Large Language Model (LLM) in an attempt to get the LLM to respond in the manner of that persona to specific survey questions.

In the simulation, the individual agents communicate with other agents and are periodically re-surveyed. Individual and collective response changes are then graphed to see how simulated opinion changes over time.

Whilst individual simulation runs can be interesting, the main idea is to explore how the model can be biased to favour one set of opinions over the other. Experiments have been done using different networks for communication and varying how much communication of each minority view occurs.

The models use a pseudo-random sequence to order interactions between agents. A seed for the pseudo-random sequence is used for each model run with the idea being that for the same seed provided, the same selections of survey records are used to form the individual agents, and the same order of interactions will happen.

Whilst the aim is to generate reproducible results, this is complicated by the fact that most contemporary LLMs are not guaranteed to respond exactly the same way to the same prompt.

The committed-minority agents are loosely modelled on **Reform UK** (climate-sceptic) and the **Green Party** (pro-climate), and they broadcast messages drawn from a fixed, curated pool of messages. The messages are synthetic but each is grounded in each party's real online climate communications (manifestos, parliamentary speeches, press statements).

## Features
- Survey-grounded citizen personas and opinion trajectories.
- Multi-day simulation of climate-policy support dynamics.
- Integration with hosted or local OpenAI-compatible LLM runtimes.
- Built-in diagnostics, outputs, and plotting workflows for analysis.

## API Keys
You need a `data/api_key.csv` file with your API keys. This file is not included in the repository for security reasons.


Create `data/api_key.csv` yourself in the following CSV format:


You must sign up with each LLM provider to obtain an API key:

- **OpenAI:** Go to [platform.openai.com/signup](https://platform.openai.com/signup) and create an account. After logging in, visit [API Keys](https://platform.openai.com/api-keys) to generate a key. Use `openai` as the API name.
- **DeepSeek:** Register at [deepseek.com](https://deepseek.com/) and follow their documentation to obtain an API key. Use `deepseek` as the API name.
- **Gemini (Google):** Go to [Google AI Studio](https://aistudio.google.com/) and sign in with your Google account. Create a new API key for the Gemini API. Use `genai` as the API name. This key is required for the new `google-genai` package.
- **PublicAI (Apertus):** Sign up at [publicai.co](https://publicai.co/) to get your API key. Use `publicai` as the API name.

You can also add your [Hugging Face](https://huggingface.co/) token for downloading private or gated models:

## Installation
```bash
pip install climate-action-gabm
```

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

## Documentation
Full documentation: https://compolis.github.io/Climate-Action-GABM/

## Acknowledgements
This project was developed with significant assistance from [GitHub Copilot](https://github.com/features/copilot) for code generation, refactoring, and documentation improvements.

We gratefully acknowledge support from the [University of Leeds](https://www.leeds.ac.uk/). Funding for this project comes from a UKRI Future Leaders Fellowship awarded to [Professor Viktoria Spaiser](https://essl.leeds.ac.uk/politics/staff/102/professor-viktoria-spaiser) (grant reference: [UKRI2043](https://gtr.ukri.org/projects?ref=UKRI2043)).
