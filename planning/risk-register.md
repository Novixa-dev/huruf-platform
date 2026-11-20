# Risk register

**Scales.** Probability and Impact use L/M/H. Severity = P × I.

**Owner.** N = Novixa · C = Client · X = external.

Review at every sprint review.

| ID | Risk | P | I | Sev | Mitigation | Owner | Affects | Status |
|---|---|---|---|---|---|---|---|---|
| R-01 | Book files are messier than assumed (scenario C) | M | H | H | Sample audit in W1; scanned material handled by agreement; extractor fixes driven by tests | N/C | Time | open |
| R-02 | Client materials arrive late (samples, files, texts, rights) | H | H | H | Materials checklist with dates; the schedule shifts by the delay (contract); work in parallel on synthetic data | C | Time | open |
| R-03 | Rights not confirmed, so works can't be published | M | H | H | `metadata_only` fallback; rights confirmation per batch; publish only confirmed batches | C | Scope | open |
| R-04 | Arabic search relevance below expectations | M | H | H | Golden normalizer; evaluation set with targets; hybrid search; synonyms; optional stem field | N | Quality | open |
| R-05 | Moyasar approval delayed or refused | M | M | M | Launch on transfers; start the application in W1; policy pages ready | C/X | Scope | open |
| R-06 | Meilisearch memory exceeds VPS RAM with ~1M pages plus vectors | M | M | M | Monitor in S04; 16 GB plan; split the search VPS if needed; tune the embedding template size | N | Cost | open |
| R-07 | Scope creep from enthusiastic feedback | H | M | H | Written scope per path; change requests with estimates; Inbox triage | N/C | Time, cost | open |
| R-08 | Single-developer capacity (illness, other projects) | M | H | H | Claude-assisted velocity; 3-week buffer in P1; no parallel large projects during P1 | N | Time | open |
| R-09 | Thin margin on the special price | H | M | H | Strict scope; track hours weekly; paid maintenance after month 3; partner-share option | N | Profit | open |
| R-10 | Payment installments delayed after the first payment | M | M | M | Milestone acceptance; code ownership transfers on full payment | C | Cash | open |
| R-11 | Security incident (scraping, account takeover, fake receipts) | L | H | M | Controls in security-and-privacy.md; reviews; monitoring | N | Trust | open |
| R-12 | Data loss | L | H | M | Weekly (configurable) off-site backups; restore drill; R2 versioning | N | Trust | open |
| R-13 | AI costs grow unexpectedly | L | M | L | Quotas, monthly cap, caching; features can be toggled | N/C | Cost | open |
| R-14 | Client feedback slow at milestones | M | M | M | 3-working-day review window; silence counts as acceptance after 7 working days (contract) | C | Time | open |
| R-15 | Third-party changes (framework versions, APIs, pricing) | M | L | L | Pin versions; follow upgrade guides; abstractions for payment and AI | N | Time | open |
