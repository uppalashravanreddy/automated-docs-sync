---
name: generate-sdlc-artifact
description: Writes a phase artifact under docs/artifacts with the standard header table. Use when producing requirements, architecture, design review, plan, review, verification, or PR documents.
---

# Generate SDLC artifact

1. Ensure `docs/artifacts/<TICKET-ID>/` exists.
2. Write the phase file with this header:

```markdown
| Field | Value |
|-------|-------|
| Ticket ID | <TICKET-ID> |
| Phase | <N — Name> |
| Status | Draft / Approved |
| Author | SDLC Pipeline (GitHub Copilot Agent Mode) |
| Date | YYYY-MM-DD |
```

3. Fill every required section. If data is missing, say why.
4. Use stable IDs for requirements, risks, and tasks.
