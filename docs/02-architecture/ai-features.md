# AI features and cost governance

Covers FR-AI-01..07 and ADR-0010 / ADR-0011.

## 1. Provider abstraction (`ADR-0010`)
```php
interface LlmProvider
{
    public function complete(LlmRequest $request): LlmResponse;
}

interface EmbeddingProvider
{
    public function embed(array $texts): array;
    public function model(): string;
}
```
- **Default LLM:** Anthropic Claude (Messages API), configurable in Filament settings (a higher-tier
  model for «اسأل حروف» and a fast, economical model for cataloging, summaries, and explanations).
- **Embeddings:** multilingual embedding model selected by benchmark in `S04-T09` to power both
  Arabic semantic search (`FR-SRCH-07`) and Phase 2 cross-lingual search (`FR-SRCH-12`).
- **Centralized `AiGateway`:** every call passes through `AiGateway`, enforcing per-feature kill
  switches, audience gates (`public`, `registered`, `subscribers`), per-user daily/monthly quotas,
  hard monthly budget caps, retries, token logging (`ai_requests`), and caching.

## 2. Feature catalog (`NVX-HRF-2026-SOW-03` §3.و)
| Feature | Phase | Flow | Guardrails |
|---|---|---|---|
| Cataloging assistant (`FR-AI-01`) | P1 | Admin clicks «اقتراح بالذكاء الاصطناعي» on a work. Sends title pages + TOC (`<= 4k` tokens) and returns schema-validated JSON `{title, subtitle, people, publisher, year_hijri, year_gregorian, section, categories, governorates, keywords, description}` into `works.ai_suggested` | Never auto-publishes or overwrites accepted fields; editor accepts/rejects per field |
| Hybrid & cross-lingual embeddings (`FR-AI-02`) | P1 (+P2) | Resumable batch job embeds page templates into Meilisearch | Shows token/cost estimate before bulk runs; respects monthly budget |
| Related works (`FR-AI-05`) | P1 | Mean work vector similarity blended with shared author/category/governorate | Published works only |
| **«اسأل حروف» (Ask Huruf, `FR-AI-03`)** | P2 | Hybrid retrieve top 24 pages → filter by `AccessResolver(AiCite)` → re-rank top 8 passages → strict citation prompt → validate `[n]` markers → return answer + work/volume/page links | 100% cited claims or explicit «لم نجد مصدرًا في المكتبة يجيب عن هذا السؤال» refusal |
| **In-reader summaries, term explanations & person cards (`FR-AI-04`)** | P2 | Summarize chapter/paper (`<= 180` words), explain a scholarly/historical term in context, or introduce a mentioned person («التعريف بعلَم») from library bios/passages; cached in `ai_summaries` | Always labelled «مولَّد بالذكاء الاصطناعي — راجع المصدر»; cached results incur zero repeat token cost |
| English title/abstract translation (`FR-AI-06`) | P2 | Drafts `title_en` and `abstract_en` from Arabic metadata | Stored in `ai_suggested` until editor approval |
| **Full cost governance (`FR-AI-07`)** | P1 | Per-feature on/off toggle, audience selector (`public` / `registered` / `subscribers`), free vs Pro plan daily quotas, and hard monthly spend cap | Automatic shutoff (`503`) + admin email/in-app alert when monthly cap is reached; conservative low defaults out of the box |

## 3. «اسأل حروف» grounding contract
- System instructions frame retrieved passages strictly as untrusted quoted data (preventing prompt
  injection embedded in text).
- Every factual statement must cite `[n]`, mapped to `{work_slug, work_title, volume, seq, printed_number, quote}`.
- Post-processor verifies each `[n]` exists and fuzzy-matches the source page (`>= 0.9`); if no
  retrieved passage supports an answer, the endpoint returns a clear Arabic refusal and suggests
  relevant library search terms (`SOW-03` §3.و).
- Output never quotes more than 2,000 characters in total and escapes all HTML.

## 4. Evaluation & safety
- **Ask Huruf benchmark (`S07-T04`):** 40 researcher Q&A pairs (including unanswerable trap queries)
  requiring citation precision `>= 0.90`, refusal accuracy `>= 0.90`, and first-token stream `< 2 s`.
- **Privacy:** no personal user fields enter LLM prompts; stored questions are anonymized after 90
  days.
