# ADR-0001: Single repository with apps/api, apps/web and tools

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** all

## Context
One senior developer working with Claude Code builds a Laravel backend, a Next.js frontend, and
Python import tools. Claude works best when one repository holds every doc, plan, and code area,
with a single CLAUDE.md and shared `.claude/` configuration.

## Options considered
1. **Separate repositories per app:** clean separation, but split context, duplicated Claude
   config, and cross-repo changes (API contract plus UI) in two PRs.
2. **Single repository, no JS monorepo tooling:** one source of truth, and atomic changes across
   API, web, and docs. Language toolchains stay independent (Composer, pnpm, pip).
3. **Single repository with Turborepo or Nx:** adds caching but little value with only one JS app.

## Decision
Option 2. The layout is `apps/api` (Laravel), `apps/web` (Next.js), `tools/` (Python), `docs/`,
`planning/`, `tracking/`, `.claude/`, and a root `Makefile` that orchestrates them.

## Consequences
- **Positive:** atomic commits per task across layers; one CLAUDE.md and one set of
  hooks and skills. Path-scoped rules keep context lean.
- **Negative:** CI must path-filter jobs; Docker builds use per-app contexts.
- **Follow-ups:** S00-T05/T06 scaffold the apps inside this layout.
