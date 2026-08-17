---
applyTo: "**/*.py"
---

# Python instructions

- Target Python 3.11+. Follow PEP 8. Keep lines at or under 100 characters.
- Use the `src/docs_sync` package. Do not add runtime third-party imports.
- Functions should be small and named for the fact they extract or the rule they enforce.
- Prefer returning `Not Found` or empty lists over raising on missing optional data.
- Raise `ValueError` only for invalid user input in the CLI validation layer.
- Tests live under `tests/unit` and `tests/integration`. Cover happy path and Not Found.
