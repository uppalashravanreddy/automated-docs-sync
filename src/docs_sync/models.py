from __future__ import annotations

from dataclasses import dataclass, field

NOT_FOUND = "Not Found"


@dataclass
class DocSnapshot:
    """Structured repository snapshot used to render DOCUMENTATION.md."""

    project_name: str = NOT_FOUND
    description: str = NOT_FOUND
    languages: list[str] = field(default_factory=list)
    dependencies: list[str] = field(default_factory=list)
    license_name: str = NOT_FOUND
    readme_summary: str = NOT_FOUND
    api_endpoints: list[str] = field(default_factory=list)
    env_var_names: list[str] = field(default_factory=list)
    scripts: list[str] = field(default_factory=list)
    github_url: str = NOT_FOUND
    source_path: str = NOT_FOUND
    warnings: list[str] = field(default_factory=list)

    def list_or_not_found(self, values: list[str]) -> str:
        cleaned = [item for item in values if item and item.strip()]
        return ", ".join(cleaned) if cleaned else NOT_FOUND
