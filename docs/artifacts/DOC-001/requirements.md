# Requirements — DOC-001

| Field | Value |
|-------|-------|
| Ticket ID | DOC-001 |
| Summary | Automated Documentation Sync |
| Phase | 1 — Requirements |
| Status | Approved |
| Author | SDLC Pipeline (GitHub Copilot Agent Mode) |
| Date | 2026-08-17 |
| Source | Capstone brief + review checklist (no separate Jira/Confluence story was attached) |

## User Story

As a developer, I want a CLI that scans a local repository (and optionally a GitHub repo) and writes a structured `DOCUMENTATION.md` snapshot so that project documentation stays aligned with the codebase, missing information is marked `Not Found` instead of guessed, and secrets never appear in the generated output.

## Elicitation questions and agreed answers

The capstone requires clarifying questions before locking requirements. No separate user-story file was provided, so these defaults were used to keep the pipeline moving. Change any answer and Phase 1 can be re-run.

| ID | Question | Agreed answer |
|----|----------|---------------|
| Q1 | What is the primary input? | A required local `--path`. Optional `--github owner/name` for remote metadata. |
| Q2 | Where is the output written? | `--output`, default `DOCUMENTATION.md`. Markdown only. |
| Q3 | Which sections are required? | Project, Description, Languages, Dependencies, License, README Summary, API Endpoints, Environment Variables (names only), Scripts, GitHub, Source Path, Warnings. |
| Q4 | How are missing fields represented? | The exact string `Not Found`. Never invent content. |
| Q5 | How are secrets handled? | Skip secret files (`.env`, keys, credential JSON). Redact token patterns. Fail if output still looks secret-bearing. |
| Q6 | What happens on empty repo / missing files / API failure? | Still generate a document. Warn. Mark affected fields `Not Found`. Exit 0 for recoverable cases. |
| Q7 | What is out of scope? | Wiki/Confluence push, auto-commit of docs, LLM rewriting, private-file exfiltration. |

## Functional Requirements

| ID | Requirement | Source | Priority |
|----|-------------|--------|----------|
| FR-1 | CLI accepts `--path`, optional `--github`, `--output`, and `--check-only`. | Q1, Q2 | Must |
| FR-2 | CLI validates that `--path` exists and is a directory. | Q1 | Must |
| FR-3 | CLI validates `--github` as `owner/name`. | Q1 | Must |
| FR-4 | CLI validates `--output` is a markdown filename. | Q2 | Must |
| FR-5 | Scanner extracts project name and description from `package.json` or `pyproject.toml`, else directory name / `Not Found`. | Q3 | Must |
| FR-6 | Scanner detects languages from source file suffixes. | Q3 | Must |
| FR-7 | Scanner extracts dependency names from `requirements*.txt`, `pyproject.toml`, and `package.json`. | Q3 | Must |
| FR-8 | Scanner extracts license from `package.json` or a LICENSE file. | Q3 | Must |
| FR-9 | Scanner summarizes the first lines of README and redacts secret-like text. | Q3, Q5 | Must |
| FR-10 | Scanner extracts HTTP routes from common Python/JS frameworks and OpenAPI path keys. | Q3 | Must |
| FR-11 | Scanner extracts environment **names** from `.env.example` and code lookups. It never reads `.env` values. | Q3, Q5 | Must |
| FR-12 | Empty repositories produce a complete document with `Not Found` fields and a warning. | Q6 | Must |
| FR-13 | Missing README/license/API/env/scripts render as `Not Found`. | Q4 | Must |
| FR-14 | GitHub API 404, timeout, or network errors do not abort local generation. Remote fields become `Not Found`. | Q6 | Must |
| FR-15 | Generated markdown always includes the required headings. | Q3 | Must |
| FR-16 | Generated markdown must not contain secret patterns. | Q5 | Must |
| FR-17 | `--check-only` runs quality checks without writing a file. | Q2 | Should |

## Non-Functional Requirements

| ID | Requirement | Metric |
|----|-------------|--------|
| NFR-1 | Implementation uses Python 3.11+ standard library only. | Zero runtime third-party dependencies |
| NFR-2 | GitHub HTTP calls time out. | 10 seconds |
| NFR-3 | Input validation failures use a distinct exit code. | Exit code 2 |
| NFR-4 | Secret leakage in generated output is a hard failure. | Exit code 3 |
| NFR-5 | Tests cover happy path, Not Found, empty repo, missing path, and API failure. | Unit + integration suite |
| NFR-6 | Secret files and VCS/vendor directories are never scanned for values. | `.env`, keys, `node_modules`, `.git` skipped |

## Constraints

- Do not invent documentation for missing fields.
- Do not persist `GITHUB_TOKEN` or any secret into output, logs, or SDLC artifacts.
- Do not add runtime packages with known vulnerabilities; keep the runtime dependency set empty.
- Human-in-the-loop: do not merge the production PR automatically.

## Acceptance Criteria

| ID | Criteria | Maps to | Testable |
|----|----------|---------|----------|
| AC-1 | Running the CLI on the happy-path fixture writes a markdown file containing project name, languages, dependencies, license, README summary, API endpoints, and env var names. | FR-1, FR-5–FR-11, FR-15 | Yes |
| AC-2 | Running the CLI on a repo missing README/license/API/env writes `Not Found` for those sections. | FR-13 | Yes |
| AC-3 | Running the CLI on an empty directory succeeds and warns that the repository is empty. | FR-12 | Yes |
| AC-4 | A missing `--path` exits with code 2 and writes no success document. | FR-2, NFR-3 | Yes |
| AC-5 | A GitHub API failure still writes local documentation and marks GitHub as `Not Found`. | FR-14 | Yes |
| AC-6 | A `.env` containing a GitHub token is not copied into the output. | FR-11, FR-16 | Yes |
| AC-7 | Quality check rejects documents that miss required headings or contain secret-like text. | FR-15, FR-16, FR-17 | Yes |

## Out of Scope

- Publishing to Confluence, SharePoint, or a docs site
- Opening a documentation PR automatically on every scan
- LLM-authored prose beyond extracted facts
- Binary, image, or generated-artifact analysis
- Writing environment variable **values**

## Assumptions

- The capstone user story is Automated Documentation Sync; the review checklist defines the edge cases.
- Local scan is the source of truth; GitHub metadata is enrichment only.
- `Not Found` is preferable to hallucinated documentation.
