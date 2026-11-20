# Huruf — المكتبة الرقمية اليمنية «حروف»

Arabic-first digital library and research database for Yemeni knowledge, built by **Novixa** for
Dr. Mohammed bin Salem bin Ali Jaber (Dar Al-Wifaq). **Private and confidential.**

- **New here?** Read [START-HERE.md](START-HERE.md).
- **Claude Code** reads [CLAUDE.md](CLAUDE.md).
- **All documentation:** [docs/README.md](docs/README.md).

## Status
- Planning system, Claude Code setup and Sprint 0 tooling are in place. See
  [tracking/PROGRESS.md](tracking/PROGRESS.md) and [tracking/HANDOFF.md](tracking/HANDOFF.md).
- Delivery plan: **Phase 1 launch in 12 weeks**, then **Phase 2 completion by about week 20**. See
  [planning/roadmap.md](planning/roadmap.md).

## Stack
- **Backend and admin:** Laravel 13 (PHP 8.4), Filament 5, Sanctum, Scout, Horizon.
- **Public site and reader:** Next.js 16 (TypeScript, Tailwind, shadcn/ui, next-intl).
- **Data and search:** PostgreSQL, Meilisearch (Arabic keyword and hybrid semantic search), Redis.
- **Files and edge:** Cloudflare R2 with Cloudflare CDN and WAF.
- **Import tools:** Python 3.12+.

See [docs/02-architecture/tech-stack.md](docs/02-architecture/tech-stack.md).

## Quick commands
```bash
make tools-install && make tools-test      # Python tools (works today)
make up                                    # local services
make check-docs                            # docs/planning integrity
python3 -m huruf_tools audit <folder> --out data/reports/<batch>
```
