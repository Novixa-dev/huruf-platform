# Huruf library interface (`frontend/`)

The public interface of Huruf (حروف — المكتبة الرقمية اليمنية), served at `/` on staging
(`https://huruf-platform.novixa.dev`). Next.js 16 App Router, Tailwind v4, Arabic RTL.

It runs on demo data (`src/components/library/libraryData.ts`) and does not call the API yet;
search, the reader and the map work inside the browser. The UI audit is in
`planning/huruf-ui-audit.md`.

## Commands
```bash
pnpm install --frozen-lockfile
pnpm dev          # http://localhost:3000
pnpm lint
pnpm typecheck    # next typegen && tsc --noEmit
pnpm build
```

## Deployment
`Dockerfile` builds a standalone server (port `3000`, user `node`). The Deploy workflow builds it as
`huruf-platform-web` after CI passes on `main`; mailcow's nginx sends every path that is not the API
or the admin panel to it (`deploy/nginx/huruf-platform.mailcow.conf`).
