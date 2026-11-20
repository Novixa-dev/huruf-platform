# ADR-0004: PostgreSQL as the system of record

- **Status:** Accepted
- **Date:** 2026-11-20

## Context
The data is relational (works, people, rights, orders) with type-specific metadata. It holds about
1M pages of text and needs strict integrity for money and access.

## Options considered
1. **PostgreSQL 18:** JSONB with GIN indexes, ICU Arabic collation, partial indexes, CTEs for
   trees, and a full-text fallback.
2. **MySQL 8:** familiar, but weaker JSON indexing and collation options for this use.

## Decision
PostgreSQL (18, with 17 as the minimum).

## Consequences
- **Follow-ups:** use JSONB for `works.meta` validated in the app, and ICU collation for Arabic
  name sorting.
