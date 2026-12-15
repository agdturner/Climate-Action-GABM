# Climate-Action-GABM

**Climate-Action-GABM** is built on the [GABM](https://github.com/compolis/GABM/) framework. It was developed to explore contemporary UK climate-policy opinion dynamics. The models simulate opinions about 6 stated policies on renewable energy, fossil-fuel extraction, fossil-fuelled cars, green housing, carbon taxation, and climate compensation. The models have two competing committed minorities that have fixed and opposing views about the stated policies, and a relatively large majority comprising individuals that may change their opinions about the stated policies.

The models initialise individual agents based on **survey data**. Each individual agent gets a **persona** derived from the survey data. Each persona is sent in a prompt to a Large Language Model (LLM) in an attempt to get the LLM to respond in the manner of that persona to specific survey questions.

In the simulation, the individual agents communicate with other agents and are periodically re-surveyed. Individual and collective response changes are then graphed to see how simulated opinion changes over time.

Whilst individual simulation runs can be interesting, the main idea is to explore how the model can be biased to favour one set of opinions over the other. Experiments have been done using different networks for communication and varying how much communication of each minority view occurs.

The models use a pseudo-random sequence to order interactions between agents. A seed for the pseudo-random sequence is used for each model run with the idea being that for the same seed provided, the same selections of survey records are used to form the individual agents, and the same order of interactions will happen.

Whilst the aim is to generate reproducible results, this is complicated by the fact that most contemporary LLMs are not guaranteed to respond exactly the same way to the same prompt.

The committed-minority agents are loosely modelled on **Reform UK** (climate-sceptic) and the **Green Party** (pro-climate), and they broadcast messages drawn from a fixed, curated pool of messages. The messages are synthetic but each is grounded in each party's real online climate communications (manifestos, parliamentary speeches, press statements).

## Installation
Install from source with project requirements:

```bash
pip install -r requirements.txt
```

## Quick start
```bash
python3 -m cag --preset smoke --dry-run
python3 -m cag --preset smoke --outdir data/output/experiments
```

## Project links
- Repository: https://github.com/agdturner/Climate-Action-GABM
- Documentation: https://compolis.github.io/Climate-Action-GABM/
