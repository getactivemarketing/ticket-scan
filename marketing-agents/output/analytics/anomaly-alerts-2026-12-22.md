## TicketScan Anomaly Alerts — 2026-12-22

### P0 — Price data outage remains unresolved

- Current `/api/admin/price-history` response is stale; newest returned record is 2026-07-24 20:01 UTC.
- `/api/admin/alerts` reports zero alerts.
- This is consistent with `PRODUCT-STATUS.md`. Do not use TicketScan price history, price trends, price alerts, or buy/wait/hold language in public copy.

### P1 — Drip campaign delivery/reporting gap

- `/api/admin/drip-stats` returned an empty sent-statistics array.
- It returned 20 pending users; the oldest sampled user is 71 days from signup and still has `last_email_sent: 0`.
- Verify the cron schedule, SMTP authentication, and sent-email persistence before relying on campaign performance.

### P1 — Conversion analytics are not instrumented

- GTM is present on all five live spot-checked routes.
- No frontend named `dataLayer.push` events were found for signup, watchlist add, comparison, or newsletter subscription.
- Visitor counts, source attribution, UTM capture, pageviews, bounce rate, and comparison volume remain unavailable.

### P1 — Public copy drift

- Repository search still finds retired price-comparison and alert language in generated/public source files.
- Marketing agents should continue to follow `marketing-agents/PRODUCT-STATUS.md` until the copy audit removes those claims.

