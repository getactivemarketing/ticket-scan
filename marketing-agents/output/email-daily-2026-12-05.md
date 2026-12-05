## Email Daily — 2026-12-05

Checked against the live admin API on 2026-12-05. The API exposes send records and subscriber records, but no provider-level delivery, bounce, open, or click telemetry.

### Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0**
- Failures/bounces: **Unavailable** — the endpoint exposes send records only.
- Pending users: **20** shown by the endpoint; all have `last_email_sent: 0`.
- Action: **Do not trigger the existing drip run.** Current templates include unsupported price-alert, price-data, or savings-report claims.

### Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **None available**
- Delivery failures: **Unavailable**
- Total recorded alerts: **0**
- Action: Price tracking remains down per `PRODUCT-STATUS.md`; do not send alert, price-movement, or buy/wait/hold copy.

### Subscriber Growth

- New subscribers today: **0**
- Source breakdown today: **None**
- Unsubscribes today: **0 observed**
- Net: **0**
- Total active: **8**
- Total records: **8**
- All-time source mix: site-footer **4**, homepage **1**, onsales **1**, api-test **1**, test **1**

### Watchlist Digest Readiness

- Watchlist items: **261** across **158** users
- Upcoming events within 14 days: **1**
- Upcoming event: **An Evening with Lord Huron** — 2026-12-06, GLC Live at 20 Monroe, Grand Rapids
- Target prices set: **0**
- Current price status: **Unavailable**
- Recommendation changes: **Unavailable**
- Send recommendation: Use `watchlist-digest-2026-12-05.md`; it contains only an upcoming-event reminder and venue/event-details CTA.

### Subject Line and CTA A/B Test

- Version A: `Your TicketScan Watchlist — one event is tomorrow`
- Version B: `An event on your watchlist is coming up tomorrow`
- Primary CTA: `View event details`
- Alternate CTA: `View my watchlist`
- CTA URL: `https://www.ticketscan.io/event/vvG1OZ_2Sbbhp3`
- Test note: Use the A/B test only if the send system supports it. Keep the primary CTA above the fold.

### Escalations

1. Pause the current drip campaign until templates are rewritten to remove unsupported price-alert, price-history, and savings-report claims.
2. Restore a verifiable price source before resuming price alerts or price-performance email.
3. Add provider telemetry for sent, bounced, opened, and clicked events; current admin endpoints cannot measure deliverability.
4. Pass to Analytics Agent 7: **0** new subscribers today, **8** active subscribers, **261** watchlist items, **158** users with watchlist items, and **0** recorded alerts.
