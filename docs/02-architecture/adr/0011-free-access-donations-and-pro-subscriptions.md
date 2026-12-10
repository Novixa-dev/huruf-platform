# ADR-0011: Free-access library model, donor support, and optional Pro subscriptions for cost-bearing features

- **Status:** Accepted
- **Date:** 2026-11-27
- **Deciders:** Client (Dr. Mohammed), Novixa (Abdulrahman), Claude (architect subagent)
- **Related:** FR-ACC-01, FR-ACC-02, FR-ACC-04, FR-COM-01, FR-COM-02, FR-COM-07, FR-AI-07, ADR-0008

## Context
Proposal v2.0 included paid book purchases, time-limited rentals, subscriber-locked books, coupons,
and a double-entry publisher revenue-share and payout ledger. During the scope review meeting
(`NVX-HRF-2026-MOM-01`) and in the signed Final Scope v3.0 (`NVX-HRF-2026-SOW-03`, Annex A to
`NVX-HRF-2026-AGR-01`), the owner decided that **all library content in Huruf must be 100% free**
for browsing, reading, and core search, with no buying, selling, or renting of books and therefore
no publisher revenue shares or royalty payouts.

At the same time, the owner requires:
1. full administrative control over how each work, collection, category, or section is exposed
   (public to all, registered readers only, view online without download, search snippets only, or
   catalog metadata only), plus which download formats (`pdf`, `docx`, `txt`, `epub`) are allowed
   and for which user tiers;
2. dedicated financial support and donation pages (suggested tiers or custom free amounts) with an
   opt-in public thank-you page for supporters;
3. optional paid subscriptions strictly for **advanced / cost-bearing capabilities** (such as
   expanded AI research quotas), while core reading and search remain free;
4. per-feature on/off switches, audience selectors (`public`, `registered`, `subscribers`, `staff`),
   per-user quotas, and hard monthly spend caps on every feature that incurs operating cost.

## Options considered
1. **Keep the full bookstore, rental, and royalty engine dormant behind flags:** preserves earlier
   specs, but adds dead schema complexity, legal/tax surface, and maintenance cost for features
   explicitly removed from the contract.
2. **Focus the domain cleanly on free content + granular access/download policies + donations +
   optional Pro feature subscriptions:** matches SOW v3.0 directly, simplifies checkout and
   accounting, and focuses engineering effort on research quality, Shamela import, search, and
   reader tools.

## Decision
Adopt Option 2:
- **Content access (`AccessResolver`):** modes are `public` (platform default, with online reading
  enabled and file download disabled unless explicitly permitted), `registered`, `search_only`
  (snippets only), `metadata_only` (catalog entry only), and `institutional` (Phase 2). Policies
  resolve from `work` → `collection` / `category` / `section` → `rights_holder` → `platform`, and
  also govern search indexing/visibility and per-format downloads (`pdf`, `docx`, `txt`, `epub`)
  by user tier (`none`, `public`, `registered`, `subscribers`). Unverified rights still force
  `metadata_only` (FR-RGT-03).
- **Support and Pro subscriptions:** orders cover `donation` (preset or custom amount, optional
  public donor wall entry upon confirmation) and `subscription` (admin-defined Pro plans that raise
  quotas or unlock cost-bearing AI/pro tools). Book `purchase`, `rental`, publisher revenue shares,
  and publisher payout ledgers are removed.
- **Cost governance:** every cost-bearing feature (AI tools, optional WhatsApp notifications) is
  gated by a typed settings policy (enabled toggle, allowed audience, per-user daily/monthly quota,
  and monthly budget ceiling with automatic shutoff).

## Consequences
- **Positive:** eliminates bookstore/royalty complexity, aligns 100% with Huruf's mission as an
  open scholarly reference, and keeps ongoing operating costs bounded.
- **Negative or risks:** donations and Pro subscriptions still require reliable receipt verification
  and auditability; `orders`, `payments`, `transfer_receipts`, and finance reconciliation remain in
  place for donations and subscriptions.
- **Follow-ups:** update PRD, `data-model.md`, `access-and-commerce.md`, `api-contract.md`, and the
  `access-policy` and `payments` skills.
