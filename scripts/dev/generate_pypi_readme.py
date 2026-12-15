"""
Generate README-pypi.md from core project docs.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README_SRC = ROOT / "README.md"
PYPI_README = ROOT / "README-pypi.md"


def _extract_section(text: str, heading: str) -> str:
    pattern = rf"## {re.escape(heading)}\n(.+?)(?:\n## |\Z)"
    match = re.search(pattern, text, re.DOTALL)
    return match.group(1).strip() if match else ""


def main() -> None:
    readme_text = README_SRC.read_text(encoding="utf-8")
    overview = _extract_section(readme_text, "Overview")
    acknowledgements = _extract_section(readme_text, "Acknowledgements")

    content = f"""<!-- Badges -->
<p align="left">
  <a href="https://github.com/agdturner/Climate-Action-GABM/blob/main/LICENSE" title="License">
    <img src="https://img.shields.io/github/license/agdturner/Climate-Action-GABM" alt="License" />
  </a>
  <a href="https://www.python.org/downloads/release/python-31212/" title="Python Version">
    <img src="https://img.shields.io/badge/python-3.12%2B-blue.svg" alt="Python Version" />
  </a>
  <a href="https://compolis.github.io/Climate-Action-GABM/" title="Documentation">
    <img src="https://img.shields.io/badge/docs-Sphinx-green" alt="Documentation" />
  </a>
</p>

# Climate-Action-GABM

{overview if overview else "Climate-Action-GABM explores UK climate-policy opinion dynamics using survey-grounded agent-based simulation built on GABM."}

## Features
- Survey-grounded citizen personas and opinion trajectories.
- Multi-day simulation of climate-policy support dynamics.
- Integration with hosted or local OpenAI-compatible LLM runtimes.
- Built-in diagnostics, outputs, and plotting workflows for analysis.

## Installation
```bash
pip install climate-action-gabm
```

## API Keys
Create `data/api_key.csv` to run LLM-backed simulations. Keep keys private and never commit them.
See [API_KEYS.md](https://github.com/agdturner/Climate-Action-GABM/blob/main/API_KEYS.md) for provider-specific setup.

## Quick start
```bash
python3 -m cag --preset smoke --dry-run
python3 -m cag --preset smoke --outdir data/output/experiments
```

## Project links
- Repository: https://github.com/agdturner/Climate-Action-GABM
- Documentation: https://compolis.github.io/Climate-Action-GABM/

## Acknowledgements
{acknowledgements if acknowledgements else "Developed with support from the University of Leeds and UKRI Future Leaders Fellowship UKRI2043."}
"""

    PYPI_README.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {PYPI_README}")


if __name__ == "__main__":
    main()
