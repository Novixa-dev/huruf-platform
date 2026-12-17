# Local development

## Services (`compose.yaml`)
| Service | Port | Notes |
|---|---|---|
| postgres | 5432 | DB `huruf`, user `huruf`, password from `.env` (`POSTGRES_PASSWORD`) |
| redis | 6379 | cache, queues, sessions |
| meilisearch | 7700 | master key from `.env` (`MEILI_MASTER_KEY`); `MEILI_ENV=development` |
| mailpit | 8025 (UI), 1025 (SMTP) | catches all local email |
| rustfs | 9000 (S3), 9001 (console) | S3-compatible (MinIO replacement, D-008); buckets `huruf-public` (public read) and `huruf-private` created by the `s3-init` job |

```bash
cp .env.example .env     # set local passwords
make up                  # docker compose up -d
make ps                  # status
make down
```

## apps/api (after S00-T05)
```bash
cd apps/api
composer install               # PHP 8.4 with intl, pdo_pgsql, redis, pcntl, gd, zip
cp .env.example .env && php artisan key:generate
php artisan migrate --seed
docker compose exec postgres createdb -U huruf huruf_test   # once, for the tests
php artisan search:configure   # after S03
php artisan horizon            # queues (or: php artisan queue:work)
php artisan serve --host=api.huruf.test --port=8000   # or Herd / Valet
```

## apps/web (after S00-T06)
```bash
cd apps/web
cp .env.example .env.local     # NEXT_PUBLIC_API_URL=http://api.huruf.test:8000
pnpm install
pnpm dev                       # http://huruf.test:3000
```

## Hosts for Sanctum cookies (ADR-0007)
Add to `/etc/hosts` (or Windows `C:\Windows\System32\drivers\etc\hosts`):
```
127.0.0.1 huruf.test api.huruf.test
```
Then set:
- `SANCTUM_STATEFUL_DOMAINS=huruf.test:3000`
- `SESSION_DOMAIN=.huruf.test`
- `FRONTEND_URL=http://huruf.test:3000`

## tools
```bash
make tools-install     # pip install -e "tools/huruf_tools[dev]"
make tools-test
python3 -m huruf_tools normalize "إِنَّ الْكِتَابَ"      # → ان الكتاب
python3 -m huruf_tools audit data/raw/b01-sample --out data/reports/b01-sample
python3 -m huruf_tools extract data/raw/b01-sample --out data/hbif/b01-sample
```

## Data folders (gitignored)
```
data/raw/<batch>/       client originals (read-only; hooks block edits)
data/hbif/<batch>/      extraction output
data/reports/<batch>/   audit and import reports
```
