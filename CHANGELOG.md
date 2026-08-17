# Changelog

## [Unreleased]

### Added — DOC-001: Automated Documentation Sync

- Stdlib-only `docs-sync` CLI that scans a local repository and writes a structured `DOCUMENTATION.md` snapshot
- `Not Found` handling for missing README, license, APIs, env vars, scripts, and empty repositories
- Secret-file skip list and token redaction so `.env` values never appear in output
- Optional GitHub metadata enrichment that degrades to `Not Found` on 404 or network failure
- Unit and integration tests (25 passed) plus a document quality gate
- Agentic SDLC customizations: Copilot agents, prompts, instructions, skills, and hooks
- Phase artifacts in `docs/artifacts/DOC-001/`
