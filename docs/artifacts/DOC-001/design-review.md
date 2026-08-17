# Design Review — DOC-001

| Field | Value |
|-------|-------|
| Ticket ID | DOC-001 |
| Summary | Automated Documentation Sync |
| Phase | 3 — Design Review |
| Status | APPROVED |
| Reviewer | SDLC Pipeline acting as senior reviewer |
| Date | 2026-08-17 |

## Review method

Reviewed `architecture.md` against `requirements.md` before production code. Focus: security, failure modes, missing-field behavior, and testability.

## Findings

| ID | Severity | Finding | Decision |
|----|----------|---------|----------|
| DR-1 | High | A naive tree walk could copy `.env` or private-key contents into README-like output. | Skip known secret filenames. Redact residual patterns. Fail the run if output still matches secret regexes. |
| DR-2 | High | GitHub enrichment could become a hard dependency and fail the whole job. | GitHub is optional. 404/timeout/network errors warn and mark `Not Found`. |
| DR-3 | Medium | LLM-generated docs would violate “never invent missing fields”. | Extraction is deterministic. Missing facts stay `Not Found`. |
| DR-4 | Medium | Adding `requests` or similar increases CVE review load (NFR-1). | Stdlib `urllib` only. Pytest is a dev extra. |
| DR-5 | Medium | Path and GitHub slug were unspecified as attack surface. | Validate existence, directory-ness, `owner/name` shape, and markdown output suffix. |
| DR-6 | Low | Language/API detection will miss uncommon stacks. | Accept as known limitation. Document in PR “Known Limitations”. |
| DR-7 | Low | Quality gate vs generate-write was ambiguous. | Generate still writes a structurally valid file; `--check-only` returns non-zero on quality issues. |

## Risks accepted

- Route regexes will not discover every framework.
- GitHub rate limits may produce `Not Found` for remote fields during busy CI.
- Binary and generated folders are ignored, so some real languages may be under-counted.

## Gaps closed in architecture.md

- Added trust boundaries and secret-file policy.
- Added exit-code contract.
- Added empty-repo and API-failure data-flow branches.
- Recorded stdlib-only decision.

## Sign-off

Architecture is approved for implementation planning. No remaining blockers.
