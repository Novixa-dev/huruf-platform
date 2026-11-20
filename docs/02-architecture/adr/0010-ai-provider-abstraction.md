# ADR-0010: AI behind provider interfaces with budgets; Claude for generation, embeddings chosen by evaluation

- **Status:** Accepted (the embedding model is decided in S04)
- **Date:** 2026-11-20
- **Related:** FR-AI-*

## Context
AI features must be affordable, controllable, and replaceable as prices and models change.
Answers must be grounded with citations.

## Options considered
1. **Direct SDK calls scattered in the code:** fast to start, but no budgets and vendor lock-in.
2. **`LlmProvider` and `EmbeddingProvider` interfaces behind an `AiGateway`** that handles
   toggles, quotas, cost logging, and retries.

## Decision
Option 2. The default LLM is Anthropic Claude (a larger model for Ask Huruf, a smaller model for
cataloging and summaries). The embedding model is chosen by retrieval evaluation on the Arabic
evaluation set. Meilisearch's REST or OpenAI-compatible embedder source is used when it fits, to
avoid running our own vector store.

## Consequences
- **Follow-ups:** S04 records the evaluation table (model, recall@10, cost per 1M tokens) here
  and sets the defaults in settings.
