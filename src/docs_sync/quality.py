from __future__ import annotations

from docs_sync.models import NOT_FOUND
from docs_sync.redactor import find_secret_matches
from docs_sync.renderer import REQUIRED_HEADINGS


def check_document_quality(markdown: str) -> list[str]:
    issues: list[str] = []
    if not markdown.strip():
        issues.append("Document is empty.")
        return issues

    if not markdown.startswith("# Repository Documentation"):
        issues.append("Missing top-level title.")

    for heading in REQUIRED_HEADINGS:
        if f"## {heading}" not in markdown:
            issues.append(f"Missing required heading: {heading}")

    secret_hits = find_secret_matches(markdown)
    if secret_hits:
        issues.append("Document contains secret-like content.")

    if "TODO" in markdown or "lorem ipsum" in markdown.lower():
        issues.append("Document contains placeholder filler text.")

    if NOT_FOUND not in markdown and "## Warnings" not in markdown:
        issues.append("Document does not follow the Not Found convention.")

    return issues
