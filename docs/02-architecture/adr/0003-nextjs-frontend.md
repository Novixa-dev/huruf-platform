# ADR-0003: Next.js 16 App Router for the public site and reader

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-SEO-*, FR-READ-*, NFR-PERF-01

## Context
Thousands of public pages must render fast for SEO in Arabic. The reader must be highly
interactive. Novixa has already shipped the Hadramout Center site with Next.js.

## Options considered
1. **Next.js App Router:** SSR, ISR, and cache tags, React Server Components, an agent-friendly
   toolchain (bundled docs, `AGENTS.md`, the DevTools MCP), and team experience.
2. **Nuxt:** similar capabilities, but no team experience.
3. **Laravel Blade or Inertia only:** one stack, but weaker for the reader UX and for ISR at the
   edge.

## Decision
Next.js 16 with TypeScript strict, Tailwind v4, shadcn/ui, and next-intl. Public catalog pages use
ISR with tag revalidation called by the API. Protected content is fetched client-side with Sanctum
cookies.

## Consequences
- **Positive:** strong SEO and performance; component reuse from the Hadramout project after
  review.
- **Negative:** two deployables; cache invalidation must be wired (`/api/revalidate`).
