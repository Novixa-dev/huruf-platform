---
paths:
  - "apps/web/**/*"
---

# Frontend rules (apps/web, Next.js 16 App Router)

- Next.js ships version-matched docs in `node_modules/next/dist/docs/`, and `apps/web/AGENTS.md`
  points to them. Read the relevant page before using an API you are unsure of. For live errors
  and routes, use the `next-devtools` MCP while `pnpm dev` is running.
- **Server Components** are the default. Add `"use client"` only for interactivity, such as the
  reader controls, search box, or forms.
- **Data.**
  - Public catalog pages fetch on the server with cache tags (`work:<slug>`, `catalog`) and ISR.
  - User-specific and protected content (reader pages, library, orders) is fetched from the
    browser with credentials (Sanctum cookie) through `src/lib/api/client.ts`.
  - Never fetch protected content at build time.
- **Types.** API types are generated from `docs/02-architecture/api-contract.md` schemas into
  `src/lib/api/types.ts`. No `any`. Run `pnpm typecheck` clean.
- **RTL and i18n.**
  - The `<html dir>` and `lang` attributes come from the locale (next-intl). Arabic is the default
    with no URL prefix; English is `/en` (Phase 2).
  - Use logical Tailwind classes only (`ms-`, `me-`, `ps-`, `pe-`, `start-`, `end-`,
    `text-start`).
  - Icons that imply direction (arrows, chevrons) flip with `rtl:rotate-180`.
  - Numbers follow the locale. Dates show Hijri and Gregorian where the design says so.
- **Components.**
  - Use shadcn/ui primitives in `src/components/ui`; feature components go in
    `src/components/<feature>`.
  - Wrap the app in Radix `DirectionProvider`.
  - Every component handles four states: loading (skeleton), empty, error, and success.
- **Fonts.** IBM Plex Sans Arabic for the UI and Amiri for reading text, via `next/font` with
  `display: swap`.
- **Accessibility.**
  - Semantic landmarks and a visible focus ring.
  - Images get `alt` text and form inputs get `label`s.
  - Contrast must reach WCAG AA.
  - The reader is fully keyboard-navigable.
- **Performance budgets** (mobile, 4G): LCP < 2.5 s, CLS < 0.1, INP < 200 ms, and the initial JS
  for public pages under 170 KB gzipped.
- **SEO.** Every public route sets `generateMetadata` (title, description, canonical, OG) and a
  JSON-LD script (Book, Person, Organization, BreadcrumbList).
- **Tests.**
  - Vitest and Testing Library for components and hooks.
  - Playwright e2e for every journey in `docs/01-product/sitemap-and-journeys.md`, using RTL
    screenshots and an axe accessibility check.
