# Roles and permissions

This document defines the roles in Huruf and the permissions behind them (`NVX-HRF-2026-SOW-03` §3.د).

- **Implementation:** `spatie/laravel-permission`. Permissions are checked by Laravel Policies, and
  Filament resources use those same Policies.
- **Staff security:** all staff roles require 2FA (FR-USR-08).
- **Pro subscriber is not a role:** it is derived at runtime from an active Pro subscription and
  expands quotas or unlocks cost-bearing/advanced features (ADR-0011). Content access and multi-format
  download rules go through `AccessResolver`.

## Roles
| Role (key) | Who | Purpose |
|---|---|---|
| `visitor` (no account) | Anyone | Browse, search, and read all `public` works (free by default), cite/share passages, and support Huruf |
| `reader` | Registered user / researcher | Access `registered`-only works and permitted downloads; sync favorites, reading lists, reading history, bookmarks, multi-color highlights, notes, saved searches, and reader customization; post moderated comments; subscribe to optional Pro AI plans |
| `contributor` (P2) | Staff of a partner university, center, or publisher | Submit works and files in `/portal` for editorial review; view own submissions and read/impact statistics (no commercial sales ledger per D-016) |
| `editor` | Huruf editorial staff | Create and edit works, people, places, and publishers; upload files; run small imports; correct reported text errors; submit drafts for review |
| `reviewer` | Senior editorial staff | Review submissions, return with notes, approve for publishing, moderate work comments |
| `librarian` | Content / library lead (`مسؤول محتوى`) | Publish and unpublish; manage sections, categories, governorates, collections, curated reading lists, rights records, and access/download policies; run bulk Shamela/PDF/Word imports |
| `finance` | Finance officer (`مسؤول مالي`) | Confirm or reject donation and Pro subscription receipts; moderate public donor thank-you wall entries; manage Pro plans, promo codes, payment gateways, and Excel finance reports |
| `admin` | Client administrator (`مدير`) | Full operational control across content, users, roles, feature switches, notifications, and reports |
| `super_admin` | Novixa technical lead | Infrastructure settings, index swaps, backups, hard AI/WhatsApp spend ceilings, and audited support impersonation |

## Permission matrix
Legend: `✓` allowed · `own` = only own institution's records · `—` not allowed.

| Permission | editor | reviewer | librarian | finance | admin | super_admin | contributor |
|---|---|---|---|---|---|---|---|
| `works.view_any` (admin) | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `works.create` / `works.update` | ✓ (draft, returned) | ✓ | ✓ | — | ✓ | ✓ | own (draft) |
| `works.submit_review` | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `works.approve` | — | ✓ | ✓ | — | ✓ | ✓ | — |
| `works.publish` / `works.unpublish` | — | — | ✓ | — | ✓ | ✓ | — |
| `works.delete` (soft) / `works.restore` | — | — | ✓ | — | ✓ | ✓ | — |
| `works.force_delete` | — | — | — | — | — | ✓ | — |
| `people/publishers/serials/events/places.manage` | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `categories/collections/reading_lists.manage` | — | — | ✓ | — | ✓ | ✓ | — |
| `rights.manage` / `rights.verify` | — | — | ✓ | — | ✓ | ✓ | — |
| `access_policies.manage` | — | — | ✓ | — | ✓ | ✓ | — |
| `content.read_any` (editorial bypass) | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `imports.run_small` (<=50 files) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `imports.run_bulk` (Shamela / batch) | — | — | ✓ | — | ✓ | ✓ | — |
| `orders.view` / `payments.review` / `donor_wall.moderate` | — | — | — | ✓ | ✓ | ✓ | — |
| `payments.refund` | — | — | — | ✓ | ✓ | ✓ | — |
| `plans/coupons/payment_methods.manage` | — | — | — | ✓ | ✓ | ✓ | — |
| `reports.content` (reads, zero-result searches) | ✓ | ✓ | ✓ | — | ✓ | ✓ | own reads |
| `reports.finance` (donations, subscriptions, xlsx) | — | — | — | ✓ | ✓ | ✓ | — |
| `cms.manage` (pages, news, announcements, media) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `engagement.manage` (error reports, comments, print requests, book requests) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `users.manage` / `roles.assign` | — | — | — | — | ✓ (not super_admin) | ✓ | — |
| `settings.general` (identity, toggles, notifications) | — | — | — | — | ✓ | ✓ | — |
| `settings.technical` (search, AI/WhatsApp spend caps, backups) | — | — | — | — | ✓ | ✓ | — |
| `audit_log.view` | — | — | ✓ | ✓ (finance) | ✓ | ✓ | — |

## Editorial workflow permissions (FR-EDT-02)
| From → To | Who |
|---|---|
| `draft` → `in_review` | editor, reviewer, librarian, admin, contributor (own) |
| `in_review` → `draft` (returned with comment) | reviewer, librarian, admin |
| `in_review` → `approved` (`in_review` with `approved_at` set) | reviewer, librarian, admin |
| `approved` → `published` | librarian, admin. Requires a verified rights record unless effective mode is `metadata_only` |
| `published` → `archived` / `archived` → `published` | librarian, admin |

## Rules
- Every `{id}` or `{uuid}` route checks ownership or permission through a Policy (no IDOR).
- Contributors are scoped by `publisher_id` (their partner institution) on every query via a panel
  global scope in `/portal`.
- Every sensitive operation (policy change, payment confirmation, budget cap edit, role assignment,
  impersonation) writes an immutable audit log entry (FR-EDT-06).
