from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from docs_sync.github_client import fetch_github_metadata
from docs_sync.quality import check_document_quality
from docs_sync.redactor import assert_no_secrets
from docs_sync.renderer import render_documentation
from docs_sync.scanner import scan_repository

GITHUB_SLUG = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="docs-sync",
        description="Scan a repository and generate a structured DOCUMENTATION.md snapshot.",
    )
    parser.add_argument("--path", required=True, help="Local repository path to scan")
    parser.add_argument("--github", help="Optional GitHub repo in owner/name form")
    parser.add_argument("--output", default="DOCUMENTATION.md", help="Output markdown path")
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate generated content without writing a file",
    )
    return parser.parse_args(argv)


def validate_path(raw: str) -> Path:
    if not raw or not raw.strip():
        raise ValueError("Path is required.")
    path = Path(raw).expanduser().resolve()
    if not path.exists():
        raise ValueError(f"Path does not exist: {raw}")
    if not path.is_dir():
        raise ValueError(f"Path is not a directory: {raw}")
    return path


def validate_github_slug(slug: str) -> str:
    cleaned = slug.strip()
    if not GITHUB_SLUG.fullmatch(cleaned):
        raise ValueError("GitHub repo must be in owner/name form.")
    return cleaned


def validate_output_path(raw: str) -> Path:
    if not raw or not raw.strip():
        raise ValueError("Output path is required.")
    path = Path(raw).expanduser()
    if path.suffix.lower() not in {".md", ".markdown"}:
        raise ValueError("Output file must be a markdown file.")
    return path


def run(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        source = validate_path(args.path)
        output = validate_output_path(args.output)
        github = validate_github_slug(args.github) if args.github else None
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    snapshot = scan_repository(source)
    if github:
        snapshot = fetch_github_metadata(github, snapshot)

    markdown = render_documentation(snapshot)
    secret_hits = assert_no_secrets(markdown)
    if secret_hits:
        print("Error: generated document contains secret-like content.", file=sys.stderr)
        return 3

    quality_issues = check_document_quality(markdown)
    if not args.check_only:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(markdown, encoding="utf-8")
        print(f"Wrote {output}")

    for issue in quality_issues:
        print(f"Quality: {issue}", file=sys.stderr)
    if quality_issues and args.check_only:
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    return run(argv)


if __name__ == "__main__":
    raise SystemExit(main())
