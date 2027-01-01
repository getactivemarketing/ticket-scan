## Email Daily — 2027-01-01

Pulled from the production admin API and a read-only production database check on 2027-01-01. No sends were triggered. Price-dependent email content is intentionally omitted because TicketScan price tracking, price history, recommendations, and price alerts are currently unavailable.

### Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: **E1: 0 · E2: 0 · E3: 0 · E4: 0 · E5: 0**
- Failures/bounces: **Not measurable** — the admin endpoint exposes no delivery-failure, bounce, open, or click telemetry.
- Pending users returned by `/api/admin/drip-stats`: **20 visible**, all with `last_email_sent: 0`; the endpoint caps this list at 20.
- Users at least 3 days old with no recorded drip send: **284** (read-only database count).
- Operational assessment: **The drip campaign is not recording or sending messages.** Escalate before relying on the campaign.

### Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **N/A — price tracking is down.**
- Delivery failures: **Not measurable**.
- Current aggregate counters: `activeAlerts: 0`, `triggeredAlerts: 0`.

Do not send copy promising price movement, price history, target-price alerts, or buy/wait recommendations.

### Subscriber Growth

- New subscribers in the last 24 hours: **0**
- Source breakdown for new subscribers: **none**
- Unsubscribes in the last 24 hours: **0 observed**
- Net observed growth: **0**
- Total active subscribers: **8**
- Current active-list source mix: `site-footer: 4 · onsales: 1 · homepage: 1 · test: 1 · api-test: 1`

### Watchlist Digest

The production watchlist contains **6 future event items across 6 users**. One event is within the next 14 days: **Phish at Madison Square Garden on January 1, 2027**. Current prices and alert status are unavailable, so the digest uses event timing, venue, and buying-safety guidance only.

Send-ready recipient blocks are in [watchlist-digest-2027-01-01.md](watchlist-digest-2027-01-01.md).

### Subject Line / CTA A/B Tests

No live A/B test was launched: the current email system exposes no experiment assignment or performance telemetry.

Recommended variants for a manually approved digest:

- Version A: `Your TicketScan Watchlist — [X] events saved`
- Version B: `Your [Event] night is on the calendar`
- Primary CTA A: `View your watchlist`
- Primary CTA B: `View event details`

Keep the primary CTA above the fold and link it to the relevant TicketScan watchlist or event page. Do not use “prices moved,” “buy now,” “set an alert,” or similar claims until the product-status restriction is cleared.

### Escalations

1. **High:** Investigate why `/api/admin/drip-stats` reports no sent rows and the database has 284 users old enough for E1 but no recorded drip sends.
2. **High:** Add delivery-failure, bounce, open, and click telemetry before optimizing deliverability or declaring campaign performance.
3. **High:** Keep price-alert and price-recommendation emails disabled while price tracking is down.
4. **Analytics handoff:** 8 active subscribers; observed 24-hour net growth 0; 6 future watchlist recipients / 6 future events.
