---
name: run-verification
description: Runs the documentation-sync unit, integration, and quality checks. Use in Phase 7 or before a PR.
---

# Run verification

```bash
python -m pip install -e ".[dev]"
python -m pytest
python -m docs_sync --path tests/fixtures/happy_repo --output DOCUMENTATION.md --check-only
```

Record the command output in `verification_report.md`.
If pytest fails, return to implementation. Do not open a PR.
