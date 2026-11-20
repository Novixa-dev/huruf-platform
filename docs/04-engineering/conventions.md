# Code conventions

Path-scoped rules in `.claude/rules/` hold the short, enforceable version of these. This page is
the reference.

## General
- English identifiers, Arabic only in translation files and content.
- Small, single-purpose units. Name things after the domain (glossary), not the framework.
- No dead code, no commented-out code, no TODO without a backlog ID (`TODO(HRF-123): …`).
- Configuration comes from environment variables or settings, never constants scattered in code.

## apps/api (Laravel)
```
app/
  Domain/
    Catalog/ {Models, Actions, Data, Enums, Policies, Events, Services}
    Text/     Access/   Commerce/   Import/   Search/   Ai/   Engagement/   Identity/
  Http/ {Controllers/Api/V1, Controllers/Webhooks, Requests, Resources, Middleware}
  Filament/ {Admin, Portal}
  Console/Commands/
  Jobs/        (thin; call Domain actions)
  Support/     (Money, HijriDate, Problem responses)
database/{migrations, factories, seeders}
tests/{Feature/Api/V1, Feature/Filament, Unit/Domain, Parity}
```
- **Naming:**
  - Actions are verbs: `PublishWork`, `ConfirmTransferPayment`.
  - DTOs are nouns with a `Data` suffix.
  - Enums are singular: `WorkStatus`, `AccessMode`.
  - Filament resources: `WorkResource`.
- **Models:** `$fillable` explicit; casts for enums, JSON, and dates. No business logic beyond
  relationships, scopes, and accessors.
- **Money:** the `App\Support\Money` value object (amountMinor, currency). Formatting lives only
  in presenters.
- **Hijri dates:** `App\Support\HijriDate` converts and formats years.
- **Errors:** throw domain exceptions that map to problem+json in `bootstrap/app.php`.
- **Static analysis:** Larastan level 6, raised to 8 for the Domain folder by S06.

## apps/web (Next.js)
```
src/
  app/[locale]/(public)/…      routes (Arabic default without prefix via next-intl middleware)
  app/[locale]/(account)/…
  app/api/revalidate/route.ts
  components/ui/ (shadcn)  components/<feature>/
  lib/api/{client.ts, server.ts, types.ts}   lib/format/{money.ts, dates.ts, arabic.ts}
  hooks/  styles/  messages/{ar.json,en.json}
tests/unit/  e2e/
```
- Components use PascalCase; hooks use `useX`; files use kebab-case except components.
- No default exports except Next.js route files.
- Data fetching for public data happens in Server Components through `lib/api/server.ts` (with
  tags). Client-side data uses TanStack Query through `lib/api/client.ts` (credentials included).
- Forms: react-hook-form plus zod schemas mirroring the API validation.
- Lint: ESLint (next plus a11y plugin plus `no-literal-string` in JSX for UI text) and Prettier.

## tools (Python)
- Package `huruf_tools`; type hints everywhere; `ruff` for lint and format; pytest.
- Pure modules (`arabic`, `structure`, `hbif`) must not do I/O. Extractors return `RawDocument`.

## Database
- Migrations are named `YYYY_MM_DD_HHMMSS_<verb>_<object>`.
- Every FK is indexed. Enum CHECK constraints apply to workflow and money states.
- Seeders must be idempotent (`updateOrCreate`).

## API
- REST plus problem+json; see `docs/02-architecture/api-contract.md`. API Resources only, never
  raw models.
- Breaking changes need `/api/v2` or an additive field. Document every change in api-contract.md
  in the same commit.
