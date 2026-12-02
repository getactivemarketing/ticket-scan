## Email Daily — 2026-12-02

Live checks completed against the deployed admin API on 2026-12-02.

### Drip Campaign

- Emails sent (24h): 0 recorded
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures: Not exposed by `/api/admin/drip-stats`
- Opens/clicks: Not exposed by the current admin API
- Pending users shown: 20; all have `last_email_sent: 0`
- Campaign status: No send records are present. Do not trigger the existing campaign until its unavailable price-alert and price-data language is reviewed.

### Price Alerts

- Alerts triggered (24h): 0 recorded
- Events with drops: None
- Delivery failures: Not exposed
- `/api/admin/alerts`: HTTP 200, `total: 0`
- Product-status note: price tracking, price history, recommendations, and price alerts remain unavailable. Public or customer-facing email must not mention them.

### Subscriber Growth

- New subscribers today: 0 (sources: none)
- Unsubscribes today: 0 visible
- Net: 0
- Total active: 8
- Total records: 8; all 8 are active
- Active source mix: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

### Watchlist Digest

- Watchlist items: 261 total; this is a saved-event count, not a count of events with working price tracking.
- Upcoming events from 2026-12-02 through 2026-12-16: 1
- Recipients with an upcoming event: 1
- Draft: [watchlist-digest-2026-12-02.md](watchlist-digest-2026-12-02.md)
- Send status: Draft only. No digest was sent.

### Subject-Line / CTA Test

- A — Personalization: `Your TicketScan watchlist update — 1 upcoming event`
- B — Urgency without price claims: `Your Lord Huron event is coming up December 6`
- Recommended test: B when recipient-level event data is available; otherwise use A.
- Primary CTA: `View your watchlist` → `https://www.ticketscan.io/watchlist`
- CTA review: Keep above the fold. Do not use “Set a price alert,” “See the price drop,” or buy/wait language.

### Escalations

1. Investigate why `/api/admin/drip-stats` has no send records despite 20 pending users, including users beyond the 30-day schedule.
2. Rewrite or pause the existing drip templates before sending; several promote unavailable price-alert or price-data functionality.
3. Add delivery-failure, bounce, open, and click telemetry to the admin reporting surface.

### Analytics Handoff

- Active subscribers: 8
- New subscribers today: 0
- Net subscriber growth: 0
- Watchlist items: 261
- Drip sends recorded: 0
- Triggered alerts recorded: 0

