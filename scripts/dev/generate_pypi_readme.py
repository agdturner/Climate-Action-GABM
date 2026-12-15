"""
Generate README-pypi.md from core project docs.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README_SRC = ROOT / "README.md"
PYPI_README = ROOT / "README-pypi.md"
USER_GUIDE = ROOT / "USER_GUIDE.md"


def _extract_section(text: str, heading: str) -> str:
    pattern = rf"## {re.escape(heading)}\n(.+?)(?:\n## |\Z)"
    match = re.search(pattern, text, re.DOTALL)
    return match.group(1).strip() if match else ""


def main() -> None:
    readme_text = README_SRC.read_text(encoding="utf-8")
    user_guide_text = USER_GUIDE.read_text(encoding="utf-8")

    overview = _extract_section(readme_text, "Overview")
    getting_started = _extract_section(user_guide_text, "Getting Started")

    install_block = ""
    for line in getting_started.splitlines():
        if "pip install -r requirements.txt" in line:
            install_block = (
                "Install from source with project requirements:\n\n"
                "```bash\n"
                "pip install -r requirements.txt\n"
                "```"
            )
            break

    if not install_block:
        install_block = (
            "```bash\n"
            "pip install climate-action-gabm\n"
            "```"
        )

    content = f"""# Climate-Action-GABM

{overview}

## Installation
{install_block}

## Quick start
```bash
python3 -m cag --preset smoke --dry-run
python3 -m cag --preset smoke --outdir data/output/experiments
```

## Project links
- Repository: https://github.com/agdturner/Climate-Action-GABM
- Documentation: https://compolis.github.io/Climate-Action-GABM/
"""

    PYPI_README.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {PYPI_README}")


if __name__ == "__main__":
    main()
