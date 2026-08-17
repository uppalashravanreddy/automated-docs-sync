---
applyTo: "**/*"
---

# Security instructions

- Do not read `.env`, `credentials.json`, or private key files for values.
- Environment variable documentation is names only.
- Never print `GITHUB_TOKEN` or Authorization headers.
- If generated markdown matches a secret regex, fail the run.
- Do not commit `.env` or real tokens. Use `.env.example` for names.
