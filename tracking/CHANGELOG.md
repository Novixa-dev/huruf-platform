# Changelog

All notable changes to Huruf. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Releases are git tags (`v0.x` during the build, `v1.0.0` at the Phase 1 launch).

## [Unreleased]
### Added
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
