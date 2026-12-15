---
name: access-policy
description: How Huruf decides who may read, search-snippet, download, print or AI-cite a work (access modes, policy resolution order, entitlements, previews). Use whenever code serves work content, builds the reader, search snippets, downloads or AI answers, or edits access settings.
paths:
  - "apps/api/app/Domain/Access/**"
  - "apps/api/app/Http/Controllers/Api/V1/*Page*"
  - "apps/api/app/Http/Controllers/Api/V1/*Read*"
  - "apps/web/src/app/**/read/**"
---

# Access policy

Full spec: `docs/02-architecture/access-and-commerce.md`.

## Modes
`public` (default, online view; download off unless enabled), `registered`, `search_only`,
`metadata_only`, `institutional` (P2). (No paid book purchases or rentals; ADR-0011.)

## Resolution
For a work, the first policy found wins, in this order:
1. **work** policy (`access_policies.scope_type = work`)
2. **collection** / **category** / **section** policy
3. **rights holder** policy (`scope_type = rights_holder`)
4. **platform** default (`scope_type = platform`, exactly one row)

A work with no verified rights record is forced to `metadata_only` until the rights record is
verified (FR-RGT-03).

## Capabilities
Ask `AccessResolver::decide(?User $user, Work $work, Capability $cap)`, where `Capability` is one of:
- `ViewMetadata`
- `SearchSnippet`
- `ReadPage(int $seq)`
- `Download(DownloadFormat $format)` (`pdf` | `docx` | `txt` | `epub`)
- `CacheOffline`
- `AiCite`

It returns a `Decision` with `allowed`, `reason`, `preview` (`allowedSeqs`), `downloadTier`, and
`allowedFormats`.

## Grants
Access is allowed when any of these holds:
- the mode is `public`;
- the mode is `registered` and the user is logged in;
- the user has an institutional license matched by email domain (Phase 2);
- for `Download(format)`: the user meets `download_tier` (`public`, `registered`, or `subscribers`
  with an active Pro subscription) AND `format` is in `allowed_formats`.

Staff with the `content.read_any` permission bypass for review.

## Rules
- Never decide access in a controller, Resource, Next.js page, or Meilisearch filter alone. Search
  may pre-filter for speed, but snippets and pages are re-checked by the resolver.
- Denied page requests return `402 Payment Required` (purchasable or subscribable) or `403` (not
  allowed), with a problem+json body that includes `preview` and `offers`.
- Cache decisions per request only (never across users).
- Every new capability or mode needs resolver tests for each mode in the table above.
