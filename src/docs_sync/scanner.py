from __future__ import annotations

from pathlib import Path

from docs_sync.extractors import (
    extract_api_endpoints,
    extract_dependencies,
    extract_env_var_names,
    extract_languages,
    extract_license,
    extract_project_meta,
    extract_readme_summary,
    extract_scripts,
)
from docs_sync.models import NOT_FOUND, DocSnapshot


def is_empty_repository(root: Path) -> bool:
    for path in root.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            return False
    return True


def scan_repository(root: Path) -> DocSnapshot:
    snapshot = DocSnapshot(source_path=str(root))
    if not root.exists():
        snapshot.warnings.append("Source path does not exist.")
        return snapshot
    if not root.is_dir():
        snapshot.warnings.append("Source path is not a directory.")
        return snapshot
    if is_empty_repository(root):
        snapshot.warnings.append("Repository is empty. All fields marked Not Found.")
        return snapshot

    name, description = extract_project_meta(root)
    snapshot.project_name = name or NOT_FOUND
    snapshot.description = description or NOT_FOUND
    snapshot.languages = extract_languages(root)
    snapshot.dependencies = extract_dependencies(root)
    snapshot.license_name = extract_license(root)
    snapshot.readme_summary = extract_readme_summary(root)
    snapshot.api_endpoints = extract_api_endpoints(root)
    snapshot.env_var_names = extract_env_var_names(root)
    snapshot.scripts = extract_scripts(root)
    return snapshot
