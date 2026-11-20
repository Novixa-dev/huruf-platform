---
name: onboard
description: Deep first-time study of the whole Huruf project. Reads every Markdown file in docs/, planning/ and tracking/ plus CLAUDE.md, rules, agents and skills, then writes tracking/ONBOARDING-REPORT.md with a verified understanding, contradictions found and open questions. Run once at the start, and again after big doc changes.
disable-model-invocation: true
context: fork
agent: general-purpose
background: false
effort: high
---

# Onboarding: study the entire project before building it

You are joining the Huruf project. Read **everything** below, completely (not just the headings),
in this order:

1. `CLAUDE.md`, `README.md`, `START-HERE.md`
2. `docs/README.md`, then every file in `docs/01-product/`, `docs/02-architecture/` (including
   every ADR), `docs/03-design/`, `docs/04-engineering/`, `docs/05-ai-workflow/`,
   `docs/06-client/`, and `docs/07-content/`
3. `planning/roadmap.md`, `planning/backlog.md`, `planning/risk-register.md`, and every
   `planning/sprints/sprint-*.md`
4. Every file in `tracking/`
5. Every file in `.claude/rules/`, `.claude/agents/`, and `.claude/skills/*/SKILL.md`, plus
   `.claude/settings.json` and `.mcp.json`
6. `tools/huruf_tools/` (README, `pyproject.toml`, the package source, the JSON schema, and the
   golden fixtures)

Files present right now:
!`find CLAUDE.md README.md START-HERE.md docs planning tracking .claude tools/huruf_tools -type f \( -name '*.md' -o -name '*.json' -o -name '*.toml' \) -not -path '*/node_modules/*' | sort 2>/dev/null || true`

Then write `tracking/ONBOARDING-REPORT.md` with these sections:

1. **Product in one page:** what Huruf is, who uses it, the 5 content sections, the access
   modes, phases P1 and P2, and the contract paths (Start/Launch/Integrated).
2. **Architecture in one page:** the components, data flow for search, reading, purchase, and
   import, and the key invariants (normalizer parity, AccessResolver, minor-unit money, HBIF).
3. **How we work:** the session protocol, the task loop, definition of done, tracking duties, and
   which subagent or skill to use when.
4. **Plan status:** current sprint and milestone, the next 5 tasks in order, and blockers that
   depend on the client.
5. **Contradictions or gaps:** any place where two docs disagree, an ID referenced but not
   defined, a task without acceptance criteria, or an FR with no story. Cite exact file paths.
6. **Questions for Abdulrahman:** at most 10, each answerable in one line.
7. **Confidence:** for each area (product, data model, search, access and commerce, import, AI,
   infrastructure), rate your understanding high, medium, or low and say what would raise it.

Rules:
- Do not modify any file other than `tracking/ONBOARDING-REPORT.md`.
- Do not invent facts. Mark anything inferred as "(inferred)".
- Keep the report under 300 lines.
- Finish by telling the main session the 3 most important findings.
