# data/ (gitignored, confidential)

Client files and everything derived from them live here and **never** enter git, issues, PRs or
chats. Only this README is tracked.

```
data/raw/<batch>/       client originals: read-only (the protect-files hook blocks edits)
data/hbif/<batch>/      extraction output (*.hbif.json + extract-report.json)
data/reports/<batch>/   audit and import reports (counts and file names only)
```

Batches: `b01-sample` (30–50 books), `b02-pilot` (300), then about 500 per batch. See
`docs/07-content/book-import-runbook.md`.
