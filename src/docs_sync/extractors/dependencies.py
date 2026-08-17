from __future__ import annotations

import json
import re
from pathlib import Path

from docs_sync.fsutil import read_text


def _from_requirements(root: Path) -> list[str]:
    names: list[str] = []
    for filename in ("requirements.txt", "requirements-dev.txt"):
        for line in read_text(root / filename).splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or stripped.startswith("-"):
                continue
            names.append(re.split(r"[<>=!~;\[]", stripped, maxsplit=1)[0].strip())
    return names


def _from_pyproject(root: Path) -> list[str]:
    text = read_text(root / "pyproject.toml")
    names: list[str] = []
    for match in re.finditer(r'^\s*"([A-Za-z0-9_.-]+)(?:[<>=!~].*)?"\s*,?\s*$', text, re.M):
        names.append(match.group(1))
    return names


def _from_package_json(root: Path) -> list[str]:
    raw = read_text(root / "package.json")
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    names: list[str] = []
    for key in ("dependencies", "devDependencies"):
        block = data.get(key)
        if isinstance(block, dict):
            names.extend(str(name) for name in block)
    return names


def extract_dependencies(root: Path) -> list[str]:
    combined = _from_requirements(root) + _from_pyproject(root) + _from_package_json(root)
    return sorted({name for name in combined if name})
