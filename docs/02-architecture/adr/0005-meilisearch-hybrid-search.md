# ADR-0005: Meilisearch for keyword and hybrid search, plus our own Arabic normalization

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-SRCH-*, FR-AI-02, NFR-PERF-02

## Context
Arabic search across about 1M pages, with facets, typo tolerance, fast suggestions, and semantic
search. Operations must stay simple on a single VPS.

## Options considered
1. **Meilisearch:** fast, simple to operate, facets, hybrid and semantic search with configurable
   embedders, Arabic tokenization (Charabia: article segmentation and diacritics removal),
   localized attributes, and index swap for zero-downtime re-indexing.
2. **OpenSearch or Elasticsearch:** an Arabic analyzer with a light stemmer, but heavier memory and
   operations (JVM, cluster tuning).
3. **PostgreSQL full-text only:** no extra service, but weak Arabic relevance, no typo tolerance,
   and slow at this scale with facets.

## Decision
Meilisearch with two indexes (`works`, `pages`). Our `search_key` normalization is applied to both
the indexed fields and the queries, so behavior does not depend on engine internals. Snippets are
re-projected onto the original text. PostgreSQL full-text is the degraded fallback.

## Consequences
- **Positive:** good relevance with low operational load.
- **Negative:** no Arabic stemming. This is mitigated by hybrid search, synonyms, and an optional
  light-stem field (re-evaluated after S04 with the evaluation set).
- **Follow-ups:** `search:configure` and `search:reindex --swap` commands; the evaluation set.
