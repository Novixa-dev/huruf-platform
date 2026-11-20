# ADR-0007: Sanctum SPA cookie authentication across web and api subdomains

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-USR-*, NFR-SEC-01

## Context
A first-party Next.js app calls a first-party Laravel API. Tokens in localStorage are exposed to
XSS.

## Options considered
1. **Sanctum stateful SPA cookies:** HttpOnly session cookie plus CSRF, which needs the same
   registrable domain (`huruf.<tld>` and `api.huruf.<tld>`).
2. **Personal access tokens in JS memory or localStorage:** simpler CORS, but weaker security.
3. **A Next.js backend-for-frontend proxying all calls:** hides the API, but adds latency and
   complexity to every request.

## Decision
Sanctum SPA authentication, with `SANCTUM_STATEFUL_DOMAINS` covering the web host, CORS with
credentials, and `SameSite=Lax` secure cookies. Server-side Next.js fetches are only for public
data.

## Consequences
- **Follow-ups:** the local development hosts are `huruf.test` and `api.huruf.test` (or localhost
  ports with matching config), documented in local-development.
