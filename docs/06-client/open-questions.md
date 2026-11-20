# Open questions (client)

Status: `open` · `asked` (date) · `answered` (copy the answer and update the affected docs) ·
`assumed` (working assumption).

| ID | Question | Why it matters | Working assumption | Affects | Status |
|---|---|---|---|---|---|
| Q-01 | Is the Saudi commercial registration in the name of Dar Al-Wifaq or the Center? Is a Saudi bank account linked to it? Who signs the Moyasar application? | Card payments (FR-COM-08) need a Saudi CR plus a linked bank account | The CR exists (per Abdulrahman); verify in week 1 | S07, ADR-0008 | open |
| Q-02 | What formats are the ~3,000 books in (DOCX, PDF text, PDF scanned, other)? How are they organized? | Import scenario A/B/C and timeline | Mostly DOCX or text PDF (scenario A or B) | S00, S02–S05 | open |
| Q-03 | The brochure reports more than 700,000 pages added by 2022. Where is that material now? Are the 3,000 books part of it? What was achieved of the 2023–2026 plan? | Scope of import; existing systems | The 3,000 books are the current digital corpus | Import plan | open |
| Q-04 | Is there an existing Huruf website or database to migrate? | Migration and redirects | No | S00 | open |
| Q-05 | What is the rights status per batch: public domain, publisher or author permission, Huruf-owned? Are there written agreements? | FR-RGT; nothing is published without verified rights | The client confirms rights per batch in writing | S02, S05 | open |
| Q-06 | Which works are free, which are for subscribers, which are for sale? Default mode? | Platform default policy (D-005) | Platform default `registered` with 10 preview pages; the client sets exceptions | S04 | open |
| Q-07 | Subscription plans and prices (monthly or yearly, student or institution) and currencies (USD, SAR, YER)? | FR-COM-01 | Yearly and monthly individual plans in USD and SAR; YER for transfers if wanted | S05 | open |
| Q-08 | Revenue share for publishers and authors (default percentage)? Do subscriptions pay holders? | FR-COM-11 | Purchases: 50% to the holder (configurable); subscriptions: platform only in P1 | S08 | open |
| Q-09 | Can the editorial team provide 50–100 real search queries researchers use, with the expected books? | Search evaluation set | Novixa drafts queries from samples; the client reviews them | S03 | open |
| Q-10 | Logo and identity for Huruf? Domain name? | Design and DNS | Novixa proposes an identity based on the brochure (maroon and gold) | S01 | open |
| Q-11 | Who are the admin users (names and roles), and who approves milestones? | Accounts and acceptance | One approver: Dr. Mohammed or his delegate | S00 | open |
| Q-12 | Should subscription revenue be distributed to rights holders by reads (P2)? | Ledger design | Not in P1 | S08 | open |
| Q-13 | How do Huruf and the Hadramout Center's "Al-Khizana al-Hadramiya" relate? Is one engine wanted for both? | Multi-tenant design and a future contract | Separate brands; engine reusable later | Architecture | open |
| Q-14 | Should English be live at the Phase 2 delivery, and who translates category names and static pages? | FR-I18N-02 | AI-assisted drafts plus client review | S08 | open |
| Q-15 | Who owns the app-store accounts (Apple and Google) and the developer fees? | FR-APP-02 | Client-owned accounts; Novixa prepares builds | S10 | open |

When a question is answered:
1. Record the answer here.
2. Add a line to `tracking/DECISIONS.md`.
3. Update the docs and tasks it affects.
