# Automated Documentation Sync

Agentic SDLC capstone: a stdlib-only CLI that scans a repository and writes a structured `DOCUMENTATION.md` snapshot. Missing facts are marked `Not Found`. Secrets are never copied into the output.

## Quick start

```bash
python -m pip install -e ".[dev]"
python -m docs_sync --path tests/fixtures/happy_repo --output DOCUMENTATION.md
python -m pytest
```

Optional GitHub enrichment:

```bash
python -m docs_sync --path . --github owner/name --output DOCUMENTATION.md
```

`GITHUB_TOKEN` is read from the environment when present. It is never written to the generated document.

## Agentic SDLC

The delivery lifecycle is driven by GitHub Copilot customizations:

| Primitive | Location |
|-----------|----------|
| Instructions | `.github/copilot-instructions.md`, `.github/instructions/` |
| Prompts | `.github/prompts/` |
| Agents | `.github/agents/` |
| Skills | `.github/skills/` |
| Hooks | `.github/hooks/`, `scripts/hooks/` |

Phase artifacts for this story live in `docs/artifacts/DOC-001/`.

## Behavior

- Empty repositories and missing files still produce a complete document.
- GitHub API failures are warnings; local scan results are kept.
- `.env` and private-key files are skipped. Token-like text is redacted.
