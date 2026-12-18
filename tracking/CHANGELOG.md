# Changelog

All notable changes to Huruf. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Releases are git tags (`v0.x` during the build, `v1.0.0` at the Phase 1 launch).

## [Unreleased]
### Added
- `frontend/`: the Huruf library interface (home, browse, discovery map, search, reader, updates) on
  demo data. Staging now serves it at `/` in place of the `apps/web` starter page.
- `frontend/`: site icon from the Huruf logo, OpenGraph and Twitter sharing metadata, accessible
  statistics and reader markup (axe), and a CI job (audit, lint, typecheck, build).
- Staging deployment files for `huruf-platform.novixa.dev`: isolated Compose stack, mailcow nginx site
  block, server release script, and `deploy.yml` workflow that runs after CI passes on `main`
  (`D-027`). Live since 2026-12-18. Staging runs lean on the shared server: 2.5 GB memory and 10 GB
  disk floors, one Horizon worker, container limits up to 2.7 GB.
- `apps/api`: Laravel 13 + Filament 5 scaffold with `/api/v1/health`, Arabic `problem+json` errors, an
  Arabic RTL admin login, Horizon, and a Dockerfile (S00-T05).
- `apps/web`: Next.js 16 scaffold with the Huruf design tokens, Arabic RTL home and 404 pages, and a
  Dockerfile (S00-T06). CI now checks both apps and builds both images.
- `ADR-0011`..`ADR-0013` and `D-015`..`D-026` aligning the platform with Final Scope v3.0 (`NVX-HRF-2026-SOW-03`).
- `huruf_tools` 0.2.0: Al-Maktaba Al-Shamela v4 SQLite (`.db` + `master.db`) and v3 Access (`.bok` via `mdbtools`) extractors, multi-volume HBIF 1.0 assembly with footnotes and authoritative TOC hints (265 tests passing).
- `.gitattributes` enforcing LF line endings for hooks, Makefile, and Python scripts across Windows/Linux.
- Repository with the Claude Code operating system, product and architecture docs, plans and
  tracking (S00-T01).
- `huruf_tools` 0.1.0: Arabic normalizer (reference implementation, normalizer v1) with shared
  golden fixtures; corpus audit with import-scenario recommendation; DOCX, DOC, TXT and PDF
  extraction to HBIF 1.0; HBIF JSON Schema and validation; quality score; duplicate detection
  (S00-T03).
- Local services (PostgreSQL 18, Redis 8, Meilisearch 1.57, Mailpit, RustFS), root Makefile and
  CI with repository guards (S00-T04).

### Changed
- Stack versions pinned; PHP 8.4 is now required; local S3 moved from MinIO to RustFS (S00-T02).
