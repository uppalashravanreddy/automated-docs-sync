# Copilot instructions — Automated Documentation Sync

This repository is an Agentic SDLC capstone. Drive work through the phase agents, prompts, skills, and hooks in `.github/`.

## Product rules

- Never invent documentation. Missing facts are the exact string `Not Found`.
- Never write secrets, tokens, or `.env` values into `DOCUMENTATION.md`, logs, or artifacts.
- Validate CLI input. Recover from empty repos, missing files, and GitHub API failures.
- Keep the runtime dependency set empty. Pytest is a development extra only.
- Do not merge the production PR. Create it and stop.

## SDLC sequence

1. Requirements → `docs/artifacts/<ID>/requirements.md`
2. Architecture → `architecture.md`
3. Design review → `design-review.md` (update architecture if needed)
4. Implementation plan → `impl-plan.md`
5. Implementation
6. Code review → `review_report.md`
7. Verification → `verification_report.md` plus tests
8. PR description → `pr-description.md` plus changelog

Never skip a phase. If tests fail, return to implementation.
