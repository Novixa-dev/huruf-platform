# Sprint 08: English UI, Partner Institutions Portal (`/portal`), and institutional access

| | |
|---|---|
| Weeks | W15–W16 (`9–22 Mar 2027`) |
| Goal | International researchers browse Huruf in English (`/en`), partner universities and publishers upload works into `/portal` for editorial review, and partner academic domains receive institutional access |
| Stories | HRF-102, HRF-131, HRF-144, HRF-150 |
| Estimate | 30 h across the 4-engineer team (with buffer for bilingual taxonomy review) |
| Milestone | — |

## Entry criteria
- Editorial reviewer assigned for AI-drafted English taxonomy and static pages (`Q-14`).

## Exit criteria
- `/en` routes pass LTR layout, language-switching, and `hreflang` SEO checks while keeping Arabic book text properly RTL inside `<bdi>` / `<article lang="ar" dir="rtl">`.
- Partner institutions submit works and files in `/portal`, strictly isolated to their own `publisher_id`, and view read/impact statistics once published (no commercial sales ledger per `D-016`).

## Tasks
- [ ] **S08-T01** English UI (`/en`), translatable taxonomy/static fields, LTR chrome, and `hreflang` SEO (HRF-150) · 14 h
  - AC: `next-intl` `en.json` complete; translatable fields for the 5 sections, 25 categories, governorates, and static pages; language switcher preserves route/query; Arabic book content renders RTL cleanly inside English chrome.
  - Plan:
  - Result:
- [ ] **S08-T02** AI-assisted English title and abstract drafts with editorial approval workflow (HRF-144) · 3 h
  - AC: batch/single-work draft action stores `title_en` / `abstract_en` flagged `ai_suggested` until editor approval (`SOW-03` §3.و).
  - Plan:
  - Result:
- [ ] **S08-T03** Partner & Contributing Institutions Portal at `/portal` with read/impact analytics (HRF-131) · 9 h
  - AC: second Filament panel scoped by `publisher_id`; partners upload works and companion PDFs into `draft`/`in_review` for Huruf editorial review before publishing (`SOW-03` §3.ط); non-commercial read and citation counts per contributed work; IDOR isolation tests.
  - Plan:
  - Result:
- [ ] **S08-T04** Institutional access by verified academic/partner email domain (HRF-102) · 4 h
  - AC: verified users on an active partner email domain unlock `institutional`-scoped works automatically via `AccessResolver`.
  - Plan:
  - Result:
- [ ] **S08-T05** Sprint review · 1 h
  - Result:

## Client this sprint
- Review English section/category labels (`Q-14`) and nominate 1–2 pilot partner institutions for `/portal` testing.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
