---
name: new-adr
description: Record a significant technical decision as an Architecture Decision Record for Huruf and log it in DECISIONS.md. Use as /new-adr "<decision title>".
argument-hint: "[decision title]"
disable-model-invocation: true
---

# New ADR: $ARGUMENTS

Existing ADRs:
!`ls docs/02-architecture/adr/ 2>/dev/null || true`

1. Take the next number (4 digits). Create `docs/02-architecture/adr/NNNN-<kebab-slug>.md` from
   `0000-template.md`.
2. Fill in:
   - Context: the problem, constraints, and the FR or story IDs involved.
   - Options considered: at least 2, with pros and cons.
   - Decision.
   - Consequences: positive, negative, and follow-ups.
   - Status: Proposed or Accepted.
3. If it supersedes an older ADR, set the old one's status to `Superseded by ADR-NNNN`.
4. Append to `tracking/DECISIONS.md`: `D-NNN | YYYY-MM-DD | <decision> | <why> | ADR-NNNN`.
5. Update any doc the decision changes (tech-stack, data model, API) and run
   `python3 scripts/check_docs.py`.
