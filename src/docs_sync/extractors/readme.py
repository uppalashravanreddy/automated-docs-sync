from __future__ import annotations

from pathlib import Path

from docs_sync.models import NOT_FOUND
from docs_sync.redactor import redact_text


def extract_readme_summary(root: Path, max_lines: int = 12) -> str:
    for filename in ("README.md", "README.rst", "README.txt", "README"):
        path = root / filename
        if not path.is_file():
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        summary_lines = [line.rstrip() for line in lines[:max_lines] if line.strip()]
        if not summary_lines:
            return NOT_FOUND
        return redact_text("\n".join(summary_lines))
    return NOT_FOUND
