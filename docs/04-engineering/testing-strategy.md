# Testing strategy

**Principle:** Claude must be able to verify its own work. Every acceptance criterion maps to an
automated check, and evidence is pasted into the task's Result line.

## Pyramid
| Layer | Tool | Scope | Runs |
|---|---|---|---|
| Unit | Pest (api), Vitest (web), pytest (tools) | Domain actions, normalizer, resolver, money, parsers, components | Every change |
| Feature/API | Pest with a Postgres test DB (and Meilisearch where needed) | Endpoints: happy path, 401/403/402/404/409/422, access matrix, state machines | Every change in api |
| Parity | Pest reading `tools/huruf_tools/fixtures/arabic-normalization.golden.json` | PHP normalizer equals the Python reference (keys and offsets) | api CI |
| Contract | Pest snapshot of Resource JSON compared with api-contract examples; web types compile against them | API and web shape drift | CI |
| E2E | Playwright with @axe-core/playwright | Journeys J1–J12 (`sitemap-and-journeys.md`), RTL screenshots at 390 and 1280 px | main and nightly |
| Search quality | `search:eval` | recall@10, nDCG@10, latency p95 | After any search change, and nightly on staging |
| Import quality | `huruf_tools` tests plus batch reports | Extraction per format; schema validity; quality scores | Per batch |
| Performance | Lighthouse CI (web), k6 smoke (api: search, page) | NFR-PERF-01..03 | Before launches (S06, S10) |
| Security | security-reviewer subagent, ZAP baseline, `composer audit`, `pnpm audit` | NFR-SEC-01 | PRs touching sensitive areas; before launches |

## Must-have test suites (non-negotiable)
1. **AccessResolver matrix:** every mode × {guest, user, subscriber, entitled, expired rental,
   staff} × every capability. The rule "unverified rights means metadata_only" is included.
2. **Commerce state machines:** order and payment transitions, double confirmation, double
   webhook, amount and currency mismatch, duplicate receipt, an expired order, refund ledger
   reversal, ledger balance.
3. **Normalizer:** the golden fixtures plus property tests (idempotence; no diacritics in keys;
   offsets map inside the source bounds).
4. **Import:** each supported format produces valid HBIF; page markers; headings; virtual pages;
   duplicates.
5. **Journeys J1–J8** green before the Phase 1 launch; J9–J12 before Phase 2 delivery.

## Test data
- Factories with states (`published()`, `withPages(50)`, `purchasable(500,'USD')`).
- A small synthetic Arabic corpus in `apps/api/database/seeders/DemoCorpusSeeder.php` (public
  domain or invented text only).
- **Never use client books in tests or fixtures.**

## Coverage targets (NFR-MAINT-01)
- At least 80% line coverage for `Domain/Access`, `Domain/Commerce`, `Domain/Search` (the
  normalizer), and `tools/huruf_tools`.
- No global target elsewhere: test behavior, not lines.

## Flaky tests
A flaky test is a bug. Quarantine it with `->skip('HRF-xxx flaky')` only together with a backlog
item, and fix it within the sprint.
