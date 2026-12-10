# Sprint 04: Research reader, personal workspace, free-access & multi-format policies, semantic search, AI cost gateway, and bulk import 1

| | |
|---|---|
| Weeks | W8–W9 (`19 Jan – 1 Feb 2027`) |
| Goal | Researchers read with full account-synced customization, multi-color highlights, read-aloud, deep-link passage sharing, favorites/reading lists/history, semantic "search by meaning", granular free-access & multi-format download controls, and ~1,800 imported books |
| Stories | HRF-054, HRF-072, HRF-074, HRF-080, HRF-081, HRF-082, HRF-084, HRF-090, HRF-091, HRF-100, HRF-101, HRF-140 |
| Estimate | 78 h across the 4-engineer team |
| Milestone | Full staging preview (admin + public site + reader + semantic search) |

## Entry criteria
- Staging live (`S03`); bulk book batches `b03…` available (`M-04`).

## Exit criteria
- `AccessResolver` matrix tests pass 100% across all free-library modes (`public`, `registered`, `search_only`, `metadata_only`, `institutional`), multi-format download rules (`PDF`, `DOCX`, `TXT`, `EPUB` × user tier), search visibility, and unverified rights (`FR-RGT-03`).
- Reader passes Playwright journeys J1, J2, and J3 on mobile (`390px`) and desktop (`1280px`).
- ~1,800 of the 3,000 books imported with QA samples and Thursday count reports.

## Tasks
- [ ] **S04-T01** `AccessResolver` for free-access modes, multi-format download tiers, offline flags, and search visibility (HRF-100) · 8 h
  - AC: hierarchical resolution (`work` → `collection`/`category`/`section` → `rights_holder` → `platform` default `public` view-only); capabilities `ViewMetadata`, `SearchSnippet`, `ReadPage`, `Download(format)`, `CacheOffline`, `AiCite`; unverified rights force `metadata_only`; full Pest matrix; `security-reviewer` pass.
  - Plan:
  - Result:
- [ ] **S04-T02** Granular policy admin, bulk apply, and `free_after` embargo job (HRF-101) · 5 h
  - AC: manage policies at platform, section, category, collection, rights-holder, and work level in Filament, including allowed download formats (`PDF`, `DOCX`, `TXT`, `EPUB`), allowed user tiers, and search indexing toggles; audited queued bulk apply.
  - Plan:
  - Result:
- [ ] **S04-T03** Reader core: page API, TOC, RTL navigation, account-synced customization (font, size, colors/theme, page width, line spacing), automatic resume, and deep-link passage sharing (HRF-080) · 15 h
  - AC: page API gated by `AccessResolver`; full typography/color/page-width customization synced to `users.preferences.reader` across devices; permanent deep links to work, page, paragraph, or selected text opening directly to the highlighted passage; quick share to WhatsApp, social, and email (with/without reference or formatting); `axe` clean.
  - Plan:
  - Result:
- [ ] **S04-T04** In-book search with direct jump and vocalized highlight (HRF-072) · 3 h
  - AC: page-ordered hits with snippets; clicking opens `?v=&p=&hl=` and highlights matches.
  - Plan:
  - Result:
- [ ] **S04-T05** Synced bookmarks, stop positions, multi-color highlights, and private notes with re-anchoring (HRF-081) · 6 h
  - AC: 4+ highlight colors and notes anchored by `{quote, prefix, suffix, start, end, content_hash}`; sync across devices; survive re-imports.
  - Plan:
  - Result:
- [ ] **S04-T06** High-res PDF, manuscript, and document viewer (side-by-side text + image) and multi-format download delivery (HRF-082) · 6 h
  - AC: lazy-loaded `pdf.js` + pan/zoom facsimile viewer; side-by-side text beside scan at `>= 1024px` where both exist; short-lived signed R2 URLs enforcing per-format (`pdf`, `docx`, `txt`, `epub`) and per-tier policy checks.
  - Plan:
  - Result:
- [ ] **S04-T07** Personal research library: favorites, last reading position, personal reading history (with clear/pause privacy toggle), bookmarks, and annotations (HRF-090) · 5 h
  - AC: unified `/account/library` tabs; strict owner-only privacy policies; reading history can be cleared or paused by the user.
  - Plan:
  - Result:
- [ ] **S04-T08** `AiGateway` and cost-feature governance: toggles, audience gates, per-user quotas, hard monthly spend ceiling, and usage dashboard (HRF-140) · 6 h
  - AC: `AiProvider` abstraction (ADR-0010); per-feature kill switch, audience (`public`/`registered`/`subscribers`), daily/monthly quotas, and hard monthly cap with automatic shutoff (`FR-AI-07`).
  - Plan:
  - Result:
- [ ] **S04-T09** Hybrid semantic search ("search by meaning") and semantic related works (HRF-074) · 8 h
  - AC: benchmark Arabic/multilingual embedders (keeping P2 cross-lingual search `FR-SRCH-12` in mind); record selection in ADR-0010/DECISIONS; conceptual `recall@10 >= 0.60`; related works inside work page and reader.
  - Plan:
  - Result:
- [ ] **S04-T10** Bulk import part 1: up to ~1,800 books (Shamela, PDF, Word + companion PDF linking) (HRF-054) · 7 h
  - AC: runbook §2 followed per batch; QA samples in `data/reports/`; PROGRESS and Thursday client counts updated.
  - Plan:
  - Result:
- [ ] **S04-T11** Sprint review · 1 h
  - Result:
- [ ] **S04-T12** In-reader Arabic read-aloud («قراءة صوتية») (HRF-084) · 3 h
  - AC: play/pause, speed selector, sentence tracking, continuous page-to-page advance, and clean fallback notice when an Arabic speech voice is unavailable on the device.
  - Plan:
  - Result:
- [ ] **S04-T13** Personal reading lists (private/public permalink) and admin curated reading lists (HRF-091) · 4 h
  - AC: researchers create, reorder, and share reading lists (`/lists/[slug]`); librarians publish featured curated lists (e.g. «مدخل إلى تاريخ اليمن»).
  - Plan:
  - Result:

## Client this sprint
- Confirm public support/donation accounts (`M-07`, `Q-17`), suggested donation tiers, and optional Pro AI subscription tiers (`M-13`).
- Rights confirmations for imported batches (`M-05`).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
