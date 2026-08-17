# Architecture — DOC-001

| Field | Value |
|-------|-------|
| Ticket ID | DOC-001 |
| Summary | Automated Documentation Sync |
| Phase | 2 — Architecture |
| Status | Approved (updated after design review) |
| Author | SDLC Pipeline (GitHub Copilot Agent Mode) |
| Date | 2026-08-17 |

## Recommendation

Build a **stdlib-only Python CLI**. Keep extraction deterministic. Treat GitHub as an optional, failure-tolerant enrichment source. Render a single markdown snapshot and run a quality/secret gate before write.

This matches the requirements: no invented content, no secret leakage, graceful empty-repo and API-failure behavior, and a small dependency surface for NFR-1 / NFR-6.

## Component diagram

```mermaid
flowchart LR
    User[User / CI] --> CLI[CLI + Input Validator]
    CLI --> Scanner[Repository Scanner]
    Scanner --> Extractors[Extractors]
    Extractors --> Snapshot[DocSnapshot]
    CLI --> GitHub[GitHub Client]
    GitHub --> Snapshot
    Snapshot --> Redactor[Secret Redactor]
    Redactor --> Renderer[Markdown Renderer]
    Renderer --> Quality[Quality Gate]
    Quality --> Writer[File Writer]
```

## Data flow

1. Validate `--path`, `--github`, and `--output`.
2. Walk the local tree, skipping VCS/vendor/secret files.
3. Extract facts into `DocSnapshot`, using `Not Found` for missing fields.
4. If `--github` is set, fetch public repo metadata. On 404/timeout/network error, keep local data and mark remote fields `Not Found`.
5. Render required markdown sections.
6. Fail closed if secret-like content remains.
7. Write the file unless `--check-only` is set.

## Key components and responsibilities

| Component | Module | Responsibility |
|-----------|--------|----------------|
| CLI | `docs_sync.cli` | Parse args, validate input, orchestrate the pipeline, set exit codes |
| Scanner | `docs_sync.scanner` | Detect empty repos, coordinate extractors |
| Project meta extractor | `extractors.project_meta` | Name, description, languages, scripts |
| Dependency extractor | `extractors.dependencies` | Manifest package names only |
| License extractor | `extractors.license_info` | LICENSE file or package license field |
| README extractor | `extractors.readme` | Short summary with redaction |
| API extractor | `extractors.api_routes` | Framework routes and OpenAPI paths |
| Env extractor | `extractors.env_vars` | Variable **names** from examples and code |
| GitHub client | `docs_sync.github_client` | Optional metadata; never logs tokens |
| Redactor | `docs_sync.redactor` | Secret file policy and pattern redaction |
| Renderer | `docs_sync.renderer` | Deterministic markdown template |
| Quality gate | `docs_sync.quality` | Heading completeness and secret/filler checks |

## Technology choices

| Concern | Choice | Why |
|---------|--------|-----|
| Language | Python 3.11+ | Matches the team’s existing capstone stack and keeps tests simple |
| HTTP | `urllib` | Avoids a runtime dependency and CVE surface |
| CLI | `argparse` | Stdlib, easy to test via `run(argv)` |
| Packaging | `src/` layout + `pyproject.toml` | Standard install and `python -m docs_sync` |
| Tests | `pytest` (dev extra only) | Unit + integration as required by Step 7 |
| Agent layer | GitHub Copilot agents, prompts, instructions, skills, hooks | Capstone mandate |

## Trust boundaries

- Local filesystem is read-only except the chosen output file.
- `.env`, private keys, and credential JSON are never opened for value extraction.
- `GITHUB_TOKEN` may be read from the environment for API auth and is never written to disk by this tool.
- Output is untrusted until the quality/secret gate passes.

## Design decisions carried from review

- Runtime dependency set is empty.
- Recoverable scan/API problems produce warnings, not crashes.
- Quality issues on generate are reported; `--check-only` treats them as failure.
- No background daemon or webhook listener in v1.
