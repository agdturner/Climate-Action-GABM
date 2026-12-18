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
  <a href="https://pypi.org/project/climate-action-gabm/" title="PyPI">
    <img src="https://img.shields.io/pypi/v/climate-action-gabm" alt="PyPI" />
  </a>
</p>

# Climate-Action-GABM

Repository: <https://github.com/compolis/Climate-Action-GABM/>
PyPI package: <https://pypi.org/project/climate-action-gabm/>
Documentation: <https://compolis.github.io/Climate-Action-GABM/>
Issue tracker: <https://github.com/compolis/Climate-Action-GABM/issues>

Current stable version: **0.10.0** (see [CHANGE_LOG.md](CHANGE_LOG.md)).


## Table of Contents
- [Overview](#overview)
- [License](#license)
- [Code of Conduct and Reporting](#code-of-conduct-and-reporting)
- [Roadmap](#roadmap)
- [Change Log](#change-log)
- [Development History](#development-history)
- [User Guide](#user-guide)
- [Developer Guide](#developer-guide)
- [Acknowledgements](#acknowledgements)


## Overview

**Climate-Action-GABM** is built on the [GABM](https://github.com/compolis/GABM/) framework. It was developed to explore contemporary UK climate-policy opinion dynamics. The models simulate opinions about 6 stated policies on renewable energy, fossil-fuel extraction, fossil-fuelled cars, green housing, carbon taxation, and climate compensation. The models have two competing committed minorities that have fixed and opposing views about the stated policies, and a relatively large majority comprising individuals that may change their opinions about the stated policies.

The models initialise individual agents based on **survey data**. Each individual agent gets a **persona** derived from the survey data. Each persona is sent in a prompt to a Large Language Model (LLM) in an attempt to get the LLM to respond in the manner of that persona to specific survey questions.

In the simulation, the individual agents communicate with other agents and are periodically re-surveyed. Individual and collective response changes are then graphed to see how simulated opinion changes over time.

Whilst individual simulation runs can be interesting, the main idea is to explore how the model can be biased to favour one set of opinions over the other. Experiments have been done using different networks for communication and varying how much communication of each minority view occurs.

The models use a pseudo-random sequence to order interactions between agents. A seed for the pseudo-random sequence is used for each model run with the idea being that for the same seed provided, the same selections of survey records are used to form the individual agents, and the same order of interactions will happen.

Whilst the aim is to generate reproducible results, this is complicated by the fact that most contemporary LLMs are not guaranteed to respond exactly the same way to the same prompt.

The committed-minority agents are loosely modelled on **Reform UK** (climate-sceptic) and the **Green Party** (pro-climate), and they broadcast messages drawn from a fixed, curated pool of messages. The messages are synthetic but each is grounded in each party's real online climate communications (manifestos, parliamentary speeches, press statements).


## License
See [LICENSE](LICENSE).


## Code of Conduct and Reporting
Please see our [Code of Conduct](CODE_OF_CONDUCT.md) for guidelines on expected behavior and reporting issues.

For security or conduct concerns, you can also use the `Contact maintainers` link on the GitHub repository, or see [SECURITY.md](.github/SECURITY.md) for details on confidential reporting.


## Roadmap
See [ROADMAP.md](documentation/planning/ROADMAP.md) for planned next steps and future goals.


## Change Log
See [CHANGE_LOG.md](CHANGE_LOG.md) for details of each release.


## Development History
The collaborative development of GABM is captured in the [DEVELOPMENT_HISTORY.md](documentation/history/DEVELOPMENT_HISTORY.md).


## User Guide
Please see the [User Guide](USER_GUIDE.md).


## Developer Guide
Please see the [Developer Guide](DEV_GUIDE.md).


## Acknowledgements
This project was developed with significant assistance from [GitHub Copilot](https://github.com/features/copilot) for code generation, refactoring, and documentation improvements.

We gratefully acknowledge support from the [University of Leeds](https://www.leeds.ac.uk/). Funding for this project comes from a UKRI Future Leaders Fellowship awarded to [Professor Viktoria Spaiser](https://essl.leeds.ac.uk/politics/staff/102/professor-viktoria-spaiser) (grant reference: [UKRI2043](https://gtr.ukri.org/projects?ref=UKRI2043)).
