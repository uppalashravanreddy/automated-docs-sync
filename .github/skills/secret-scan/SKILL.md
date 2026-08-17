---
name: secret-scan
description: Checks generated documentation and diffs for secret-like content. Use before committing DOCUMENTATION.md or opening a PR.
---

# Secret scan

Before finishing implementation or a PR:

1. Search output and staged files for `.env` values, `ghp_`, `github_pat_`, `AKIA`, and private key headers.
2. Confirm environment documentation lists names only.
3. If a match is found, stop and fix the extractor or redactor. Do not commit the leak.
