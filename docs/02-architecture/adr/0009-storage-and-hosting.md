# ADR-0009: Single VPS + Cloudflare (CDN/WAF) + R2 object storage

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** NFR-COST-01, NFR-AVAIL-01

## Context
The client wants low running costs (target ≤ US$25/month at launch). Traffic is unknown but modest
at first. PDFs and facsimiles may grow to hundreds of GB.

## Options considered
1. **A single VPS with Docker Compose, plus Cloudflare and R2:** cheap, simple, with free egress
   on R2 and a CDN in front.
2. **Managed PaaS (for example Vercel plus Laravel Cloud plus managed Postgres):** less operations
   work, but a higher and less predictable monthly cost.
3. **Kubernetes:** unjustified at this scale.

## Decision
Option 1, with a documented scale path:
1. a bigger VPS;
2. move Meilisearch to its own VPS;
3. managed Postgres.

## Consequences
- **Negative:** single-node availability. This is mitigated by off-site backups, the restore
  drill, and RTO ≤ 8 h, which the client accepts as the NFR.
- **Follow-ups:** compose `prod` profile, the deploy workflow, backups (S06).
