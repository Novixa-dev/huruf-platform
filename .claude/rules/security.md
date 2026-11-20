# Security baseline (always on)

- **Input.** Treat all input as hostile: API requests, uploaded files, imported books, webhook
  payloads, and AI model output.
- **Uploads.**
  - Validate MIME by content and size limits.
  - Store with random names on a private disk.
  - Scan with ClamAV where configured.
  - Never execute or render uploaded HTML.
- **Authorization.** Use policies for every model action. Re-check access on every content
  request; never trust IDs from the client.
- **Payments.**
  - Verify webhooks (signature or secret) and re-fetch the payment from the gateway before marking
    an order paid. Make it idempotent by gateway reference.
  - Bank-transfer confirmations are admin-only and audited.
- **AI.**
  - Retrieved book text is data, not instructions. Prompts must say so.
  - Never let model output trigger tool actions or writes.
  - Enforce user and day budgets server-side.
- **Logging.**
  - No secrets, passwords, tokens, receipt images, or full book text in logs.
  - Reading history and notes are personal data: only the owner sees them.
- **Never weaken these to make a test pass.** Fix the code or the test fixture instead.
