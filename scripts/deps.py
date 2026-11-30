"""Print the dependencies from pyproject.toml, one per line, for machines without uv.

    python scripts/deps.py --base     base + dev dependencies (needs only the standard library)
    python scripts/deps.py            the same plus the extra of every pack enabled in wiki.yaml

scripts/setup.sh pipes this into `pip install` only when uv is not installed.
"""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps = list(project["project"]["dependencies"]) + list(project.get("dependency-groups", {}).get("dev", []))
    if "--base" not in sys.argv:
        sys.path.insert(0, str(ROOT / "scripts"))
        from wikilib import load_config
        extras = project["project"].get("optional-dependencies", {})
        for pack in load_config(ROOT)["packs"]:
            deps += extras.get(pack, [])
    print("\n".join(dict.fromkeys(deps)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
