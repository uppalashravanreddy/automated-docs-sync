from __future__ import annotations

import re
from pathlib import Path

from docs_sync.extractors.project_meta import iter_source_files
from docs_sync.redactor import is_secret_file

SAFE_ENV_FILENAMES = {".env.example", ".env.sample", ".env.template"}

ENV_NAME_IN_CODE = (
    re.compile(r"""os\.environ(?:\.get)?\(\s*['\"]([A-Z][A-Z0-9_]+)['\"]"""),
    re.compile(r"""process\.env\.([A-Z][A-Z0-9_]+)"""),
    re.compile(r"""getenv\(\s*['\"]([A-Z][A-Z0-9_]+)['\"]"""),
)

ENV_NAME_IN_EXAMPLE = re.compile(r"^([A-Z][A-Z0-9_]+)=", re.M)


def extract_env_var_names(root: Path) -> list[str]:
    names: set[str] = set()
    for path in iter_source_files(root):
        if is_secret_file(path.name) and path.name.lower() not in SAFE_ENV_FILENAMES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if path.name.lower() in SAFE_ENV_FILENAMES:
            names.update(ENV_NAME_IN_EXAMPLE.findall(text))
            continue
        if path.suffix.lower() not in {".py", ".js", ".ts", ".tsx", ".jsx"}:
            continue
        for pattern in ENV_NAME_IN_CODE:
            names.update(pattern.findall(text))
    return sorted(names)
