# Decisions

One line per decision, newest last. Significant decisions also get an ADR
(`docs/02-architecture/adr/`). Never delete a line: supersede it with a new one that says so.

| ID | Date | Decision | Why | Link |
|---|---|---|---|---|
| D-001 | 2026-11-20 | One monorepo: `apps/api`, `apps/web`, `tools/`, docs, planning and tracking | Atomic changes across layers; one Claude Code setup | ADR-0001 |
| D-002 | 2026-11-20 | Laravel 13 + Filament 5 for API and admin; Next.js 16 for the public site | Fast admin delivery; SEO and performance for readers | ADR-0002, ADR-0003 |
| D-003 | 2026-11-20 | PostgreSQL 18 as the system of record; Meilisearch for search | Relational integrity for rights and money; fast Arabic-friendly search with hybrid mode | ADR-0004, ADR-0005 |
| D-004 | 2026-11-20 | Western digits (0–9) in UI chrome; book text keeps its original digits | Consistency in forms, prices and dates; fidelity to sources | [ui-copy-arabic](../docs/03-design/ui-copy-arabic.md) |
| D-005 | 2026-11-20 | Platform default access policy `registered` with a 10-page preview (working assumption) | Grows the reader base while protecting rights; confirm with the client (Q-06) | [data-model](../docs/02-architecture/data-model.md) |
| D-006 | 2026-11-20 | Backups weekly by default (Friday 03:00 Asia/Aden), keep 4 weekly + 3 monthly; configurable in settings | Client asked for fewer backups and control in settings | [operations](../docs/02-architecture/infrastructure-and-operations.md) |
| D-007 | 2026-11-20 | Normalizer v1 processes text cluster by cluster and removes every format character (Cf) from search keys | Exact offsets for highlights; one simple, complete rule for invisible characters in both implementations | [search-and-arabic §2](../docs/02-architecture/search-and-arabic.md) |
| D-008 | 2026-11-20 | Local S3 is RustFS (`rustfs/rustfs`), not MinIO; production stays on Cloudflare R2 | MinIO community images are no longer published on Docker Hub | [tech-stack](../docs/02-architecture/tech-stack.md) |
| D-009 | 2026-11-20 | PDF extraction relies on MuPDF's right-to-left ordering; `huruf_tools` repairs numbers, brackets, punctuation and run order, verified by real-PDF tests; prefer DOCX sources | Measured MuPDF 1.28 behavior on Arabic PDFs; a MuPDF upgrade that changes it fails the tests | [huruf_tools README](../tools/huruf_tools/README.md) |
| D-010 | 2026-11-20 | PHP 8.4 is required for `apps/api` | Pest 5, spatie/laravel-activitylog 5 and spatie/laravel-backup 10 need PHP ^8.4 | [tech-stack](../docs/02-architecture/tech-stack.md) |
| D-011 | 2026-11-20 | Bank transfer with receipt upload in Phase 1; card payments (Moyasar) after merchant approval, behind `PaymentGateway` | Launch is not blocked by merchant onboarding (Q-01) | ADR-0008 |
| D-012 | 2026-11-20 | AI behind `AiProvider`; Claude by default; embeddings chosen by evaluation; hard monthly cost cap | Swap providers without code changes; predictable costs | ADR-0010 |
| D-013 | 2026-11-20 | The import contract is HBIF 1.0 JSON produced by the Python tools and validated against its schema | Testable, re-runnable migration; Laravel ingests only valid files | ADR-0006 |
| D-014 | 2026-11-20 | Prices, costs and commercial documents stay outside this repository | Confidentiality; the repo may be shared with collaborators | `.claude/rules/docs-and-tracking.md` |
