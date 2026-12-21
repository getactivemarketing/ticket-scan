## TicketScan Anomaly Alerts — 2026-12-21

### P0 — Price data remains stale

- `/api/admin/price-history` newest record: `2026-07-24T20:01:07.151Z`.
- No price alerts have fired (`total: 0`).
- This is a confirmed continuation of the known outage, not a newly detected recovery.

### P1 — Drip campaign has no recorded sends

- `/api/admin/drip-stats` returned an empty sent-email stats array.
- 20 users are pending, all with `last_email_sent: 0`.
- Verify cron execution, eligibility query, SMTP credentials, and `drip_emails_sent` writes.

### P1 — Analytics reporting is incomplete

- No unique visitors, sessions, traffic source, UTM, pageview, bounce-rate, or comparison-run data is available from the current admin API.
- GTM is present in the root layout and homepage HTML, but conversion events were not verifiable from source inspection.

### P1 — Public copy contradicts product status

- `web/public/llms.txt` still advertises price history, live price comparison, and price-drop alerts.
- `web/src/data/worldcup.ts` still contains several “set a price alert” and price-statistic claims.
- These should be routed to the product-status cleanup queue before marketing agents consume or republish them.

### Watch item — Competitor positioning

- SeatGeek is emphasizing conversational/AI discovery and ChatGPT/Spotify distribution.
- StubHub’s updated buyer terms are a consumer-trust story worth monitoring.
- Vivid Seats is actively pushing first-order and high-cart promotions.
