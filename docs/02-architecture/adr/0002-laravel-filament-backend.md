# ADR-0002: Laravel 13 + Filament 5 for API, admin and contributor portal

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-EDT-*, FR-IMP-05, FR-COM-04, FR-PRT-01

## Context
Huruf needs a rich Arabic admin covering catalog, editorial workflow, rights, import review,
finance confirmation, and reports. It also needs reliable queues for import, indexing, and AI;
mature authentication; and fast delivery on a fixed budget.

## Options considered
1. **Laravel + Filament:** the admin is built from resources with policies, there is a second
   panel for the portal, plus Horizon queues, Scout, Sanctum, a large ecosystem, and Laravel Boost
   for AI agents. Filament 5 (Livewire 4) supports RTL and translations.
2. **NestJS + a custom admin:** TypeScript end to end, but the admin must be built by hand (weeks
   of work) and the queue and admin ecosystems are thinner.
3. **Payload CMS (Next.js-native):** a good admin, but heavy batch processing (import,
   re-indexing), complex finance workflows, and Arabic search integration are less proven there.
   It would also tie the admin to the frontend deployment.

## Decision
Laravel 13 (PHP 8.4, required by Pest 5 and current Spatie packages) with Filament 5. The admin panel is at `/admin`; the contributor portal
(P2) is a second panel at `/portal`.

## Consequences
- **Positive:** the fastest route to a professional admin, with Policies reused by both the API
  and Filament.
- **Negative:** two languages (PHP and TypeScript); Livewire-based admin UI conventions.
- **Follow-ups:** install Laravel Boost so Claude gets version-correct Laravel and Filament
  guidance.
