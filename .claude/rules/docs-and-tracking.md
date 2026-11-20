---
paths:
  - "docs/**/*.md"
  - "planning/**/*.md"
  - "tracking/**/*.md"
---

# Docs, planning and tracking rules

- **IDs are stable.**
  - Functional requirements are `FR-<AREA>-NN` (PRD).
  - Stories are `HRF-NNN` (backlog).
  - Tasks are `SNN-TNN` (sprint files).
  - ADRs are `ADR-NNNN`.
  - Never renumber. Mark obsolete items `~~struck~~` with a note.
- **Sprint task checkboxes** use `- [ ]`, `- [~]` (in progress), `- [x]` (done), and `- [!]`
  (blocked: say why). Every `[x]` needs evidence: a commit hash, test command, or link.
- **Update rhythm.**
  - After each task: update the sprint task, `tracking/PROGRESS.md` (sprint table), and
    `tracking/CHANGELOG.md` (Unreleased).
  - End of session: rewrite `tracking/HANDOFF.md` (max 60 lines) and append to
    `tracking/SESSION-LOG.md`.
- **Decisions.** Small decisions get one line in `tracking/DECISIONS.md`. Significant ones
  (architecture, dependency, data format, security) need an ADR in `docs/02-architecture/adr/` plus
  a DECISIONS line.
- **Integrity.** Run `make check-docs` after editing docs. It validates links, ID uniqueness, and
  references between backlog, PRD, and sprints.
- **Language.** Engineering docs are in English. Client-facing text and UI copy are in Arabic.
- **Confidentiality.** Never paste book content or client personal data into docs. Pricing
  internals stay outside this repo.
