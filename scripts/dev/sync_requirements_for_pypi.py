"""
Sync requirements.txt into setup.cfg and pyproject.toml dependency metadata.
"""

from __future__ import annotations

import configparser
from pathlib import Path
import sys

import tomlkit

ROOT = Path(__file__).resolve().parents[2]
REQ_TXT = ROOT / "requirements.txt"
REQ_LOCAL_TXT = ROOT / "requirements-local.txt"
SETUP_CFG = ROOT / "setup.cfg"
PYPROJECT = ROOT / "pyproject.toml"


def _read_requirements(path: Path) -> list[str]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as handle:
        return [
            line.strip()
            for line in handle
            if line.strip() and not line.lstrip().startswith("#")
        ]


def _update_setup_cfg(reqs: list[str], local_reqs: list[str]) -> None:
    if not SETUP_CFG.exists():
        return
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read(SETUP_CFG)

    if "options" not in config:
        config["options"] = {}
    config["options"]["install_requires"] = "\n" + "\n".join(f"    {r}" for r in reqs)

    if "options.extras_require" not in config:
        config["options.extras_require"] = {}
    config["options.extras_require"]["llm-local"] = "\n" + "\n".join(
        f"    {r}" for r in local_reqs
    )

    with SETUP_CFG.open("w", encoding="utf-8") as handle:
        config.write(handle)
    print(f"Updated requirements in {SETUP_CFG}")


def _update_pyproject(reqs: list[str], local_reqs: list[str]) -> None:
    if not PYPROJECT.exists():
        return
    with PYPROJECT.open(encoding="utf-8") as handle:
        pyproject = tomlkit.parse(handle.read())

    project = pyproject.get("project")
    if project is None:
        print(f"[project] section missing in {PYPROJECT}", file=sys.stderr)
        sys.exit(1)

    project["dependencies"] = tomlkit.array(reqs)
    if "optional-dependencies" not in project:
        project["optional-dependencies"] = {}
    project["optional-dependencies"]["llm-local"] = tomlkit.array(local_reqs)

    with PYPROJECT.open("w", encoding="utf-8") as handle:
        handle.write(tomlkit.dumps(pyproject))
    print(f"Updated requirements in {PYPROJECT}")


def main() -> None:
    reqs = _read_requirements(REQ_TXT)
    local_reqs = _read_requirements(REQ_LOCAL_TXT)
    _update_setup_cfg(reqs, local_reqs)
    _update_pyproject(reqs, local_reqs)
    print("Requirements sync complete.")


if __name__ == "__main__":
    main()
