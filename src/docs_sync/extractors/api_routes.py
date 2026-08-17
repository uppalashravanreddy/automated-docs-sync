from __future__ import annotations

import re
from pathlib import Path

from docs_sync.extractors.project_meta import iter_source_files

ROUTE_PATTERNS = (
    re.compile(
        r"@(?:app|bp|blueprint|router)\.(get|post|put|patch|delete|route)\(\s*['\"]([^'\"]+)",
        re.I,
    ),
    re.compile(r"@app\.(get|post|put|patch|delete)\(\s*['\"]([^'\"]+)", re.I),
    re.compile(r"(?:app|router)\.(get|post|put|patch|delete)\(\s*['\"]([^'\"]+)", re.I),
)

OPENAPI_PATH = re.compile(r'(?m)^ {2}(/[^:\s]+):')


def extract_api_endpoints(root: Path) -> list[str]:
    endpoints: set[str] = set()
    for path in iter_source_files(root):
        if path.suffix.lower() not in {".py", ".js", ".ts", ".yml", ".yaml", ".json"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if path.suffix.lower() in {".yml", ".yaml"}:
            for match in OPENAPI_PATH.finditer(text):
                endpoints.add(match.group(1))
            continue
        for pattern in ROUTE_PATTERNS:
            for match in pattern.finditer(text):
                method = match.group(1).upper()
                route = match.group(2)
                if method == "ROUTE":
                    endpoints.add(route)
                else:
                    endpoints.add(f"{method} {route}")
    return sorted(endpoints)
