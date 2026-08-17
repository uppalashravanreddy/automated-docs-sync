from __future__ import annotations

import json
import re
from pathlib import Path

from docs_sync.fsutil import read_text
from docs_sync.models import NOT_FOUND

LANGUAGE_BY_SUFFIX = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".jsx": "JavaScript",
    ".java": "Java",
    ".go": "Go",
    ".rs": "Rust",
    ".rb": "Ruby",
    ".cs": "C#",
    ".php": "PHP",
    ".kt": "Kotlin",
}

SKIP_DIR_NAMES = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    "dist",
    "build",
    ".pytest_cache",
    ".mypy_cache",
}


def iter_source_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        files.append(path)
    return files


def _package_json(root: Path) -> dict:
    raw = read_text(root / "package.json")
    if not raw:
        return {}
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def _pyproject_name_and_description(root: Path) -> tuple[str, str]:
    text = read_text(root / "pyproject.toml")
    if not text:
        return NOT_FOUND, NOT_FOUND
    name_match = re.search(r'(?m)^name\s*=\s*"([^"]+)"', text)
    desc_match = re.search(r'(?m)^description\s*=\s*"([^"]+)"', text)
    name = name_match.group(1) if name_match else NOT_FOUND
    description = desc_match.group(1) if desc_match else NOT_FOUND
    return name, description


def extract_project_meta(root: Path) -> tuple[str, str]:
    package = _package_json(root)
    if package.get("name"):
        description = str(package.get("description") or "").strip() or NOT_FOUND
        return str(package["name"]), description

    name, description = _pyproject_name_and_description(root)
    if name != NOT_FOUND:
        return name, description

    return root.name or NOT_FOUND, NOT_FOUND


def extract_languages(root: Path) -> list[str]:
    found: set[str] = set()
    for path in iter_source_files(root):
        language = LANGUAGE_BY_SUFFIX.get(path.suffix.lower())
        if language:
            found.add(language)
    return sorted(found)


def extract_scripts(root: Path) -> list[str]:
    scripts: list[str] = []
    package = _package_json(root)
    npm_scripts = package.get("scripts")
    if isinstance(npm_scripts, dict):
        scripts.extend(sorted(str(name) for name in npm_scripts if name))

    pyproject = read_text(root / "pyproject.toml")
    for match in re.finditer(r'(?m)^([A-Za-z0-9_-]+)\s*=\s*"([^"]+:[^"]+)"', pyproject):
        if match.group(1) not in {"name", "description", "readme", "requires-python"}:
            scripts.append(match.group(1))

    return sorted(set(scripts))
