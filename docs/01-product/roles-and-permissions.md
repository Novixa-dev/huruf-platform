# Roles and permissions

This document defines the roles in Huruf and the permissions behind them.

- **Implementation:** `spatie/laravel-permission`. Permissions are checked by Laravel Policies, and
  Filament resources use those same Policies.
- **Staff security:** staff roles require 2FA (FR-USR-08).
- **Subscriber is not a role:** it is derived at runtime from an active subscription. The
  `AccessResolver` handles it, not the role system.

## Roles
| Role (key) | Who | Purpose |
|---|---|---|
| `visitor` (no account) | Anyone | Browse, search, and read public works |
| `reader` | Registered user | Registered-only works, library, bookmarks, notes, purchases, subscriptions |
| `contributor` (P2) | Staff of a partner institution | Submit works and files in `/portal`; see own submissions and stats |
| `editor` | Huruf editorial staff | Create and edit works, people, and publishers; upload files; run small imports; submit for review |
| `reviewer` | Senior editorial staff | Review submissions, return with comments, approve for publishing |
| `librarian` | Library lead | Publish and unpublish; manage categories, collections, rights, policies; run bulk import |
| `finance` | Finance officer | Confirm or reject receipts; refunds; plans and coupons; finance reports |
| `admin` | Client administrator | Everything except technical settings; users and roles |
| `super_admin` | Novixa technical lead | Technical settings, re-indexing, backups, AI budgets, impersonation (audited) |

## Permission matrix
Legend: ✓ allowed · own = only own records · — not allowed.

| Permission | editor | reviewer | librarian | finance | admin | super_admin | contributor |
|---|---|---|---|---|---|---|---|
| `works.view_any` (admin) | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `works.create` / `works.update` | ✓ (draft, returned) | ✓ | ✓ | — | ✓ | ✓ | own (draft) |
| `works.submit_review` | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `works.approve` | — | ✓ | ✓ | — | ✓ | ✓ | — |
| `works.publish` / `works.unpublish` | — | — | ✓ | — | ✓ | ✓ | — |
| `works.delete` (soft) / `works.restore` | — | — | ✓ | — | ✓ | ✓ | — |
| `works.force_delete` | — | — | — | — | — | ✓ | — |
| `people/publishers/serials/events.manage` | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `categories/collections.manage` | — | — | ✓ | — | ✓ | ✓ | — |
| `rights.manage` / `rights.verify` | — | — | ✓ | — | ✓ | ✓ | — |
| `access_policies.manage` | — | — | ✓ | — | ✓ | ✓ | — |
| `content.read_any` (bypass access) | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `imports.run_small` (≤50 files) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `imports.run_bulk` | — | — | ✓ | — | ✓ | ✓ | — |
| `orders.view` / `payments.review` | — | — | — | ✓ | ✓ | ✓ | — |
| `payments.refund` | — | — | — | ✓ | ✓ | ✓ | — |
| `plans/coupons/bank_accounts.manage` | — | — | — | ✓ | ✓ | ✓ | — |
| `reports.content` | ✓ | ✓ | ✓ | — | ✓ | ✓ | own |
| `reports.finance` | — | — | — | ✓ | ✓ | ✓ | own earnings |
| `cms.manage` (pages, news, media) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `engagement.manage` (error reports, requests, reviews) | ✓ | ✓ | ✓ | — | ✓ | ✓ | — |
| `users.manage` / `roles.assign` | — | — | — | — | ✓ (not super_admin) | ✓ | — |
| `settings.general` | — | — | — | — | ✓ | ✓ | — |
| `settings.technical` (search, AI budgets, backups) | — | — | — | — | view | ✓ | — |
| `audit_log.view` | — | — | ✓ | ✓ (finance) | ✓ | ✓ | — |

## Workflow permissions (FR-EDT-02)
| From → To | Who |
|---|---|
| draft → in_review | editor, reviewer, librarian, admin, contributor (own) |
| in_review → draft (returned with comment) | reviewer, librarian, admin |
| in_review → approved (still `in_review` with an `approved_at` set) | reviewer, librarian, admin |
| approved → published | librarian, admin. Requires a verified rights record unless the policy is `metadata_only` |
| published → archived / archived → published | librarian, admin |

## Rules
- Every `{id}` route checks ownership or permission through a Policy (no IDOR).
- Contributors are scoped by `publisher_id` (their institution) on every query, in a global scope
  for the portal panel.
- Impersonation (super_admin only) is logged and shows a banner.
