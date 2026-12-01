## Email Daily — 2026-12-01

Snapshot taken at 2026-12-01 06:22 EST from the deployed admin API.

### Drip Campaign

- Emails sent (24h): 0 recorded
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures: Not exposed by the endpoint
- Campaign state: `/api/admin/drip-stats` returned no send records. It returned 20 pending users, including users older than the scheduled 30-day window, so the drip appears inactive or unrecorded.
- Opens/clicks: Not tracked or exposed by the current admin API.

### Price Alerts

- Alerts triggered (24h): 0 recorded
- Events with drops: None
- Delivery failures: Not exposed
- `/api/admin/alerts` responded successfully with an empty result (`total: 0`).
- Product-status note: price tracking, price history, recommendations, and price alerts are currently down. No email copy should mention them.

### Subscriber Growth

- New subscribers today: 0
- Sources for new subscribers today: None
- Unsubscribes today: 0 visible; the API returned 8 total rows, all active
- Net: 0
- Total active: 8
- Source mix, all active subscribers: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

### Watchlist Digest — Draft, Not Sent

Price fields, price movement, and buy/hold recommendations are intentionally omitted because those product features are unavailable.

**Subject:** Your TicketScan watchlist update — 1 upcoming event

**Preview:** One event on your watchlist is coming up soon. Check the event details and venue information.

Hi there,

Here’s today’s update on your TicketScan watchlist:

📅 **An Evening with Lord Huron** — December 6, 2026 at GLC Live at 20 Monroe in Grand Rapids.

TicketScan can help you review the event details, onsale information, available buying links, and venue guidance. As always, compare the all-in price and fees before checking out.

**CTA:** View your watchlist

**Send status:** Draft only. No digest was sent by this run.

### Subject-Line A/B Variants

- **A — Personalization:** Your TicketScan watchlist update — 1 upcoming event
- **B — Urgency without price claims:** Your Lord Huron event is coming up December 6
- **Recommended test:** B, if the recipient-level event name is available; otherwise use A.

### CTA Review

- Primary CTA: “View your watchlist”
- Destination: `/watchlist`
- Keep above the fold.
- Do not use “Set a price alert,” “See the price drop,” or buy/wait language while price tracking is down.

### Escalation

1. Investigate why `/api/admin/drip-stats` has no send records despite 20 pending users, including users past the drip schedule.
2. Add delivery-failure, bounce, open, and click telemetry before reporting those metrics.
3. Do not manually trigger `/api/admin/drip-run` until the price-alert language is removed or the product-status restriction is resolved; the existing drip copy promotes unavailable price alerts.

### Analytics Handoff

- Active subscribers: 8
- New subscribers in the last 24 hours: 0
- Net subscriber growth: 0
- Watchlist items: 261 total; this is a usage count, not a count of events with working price tracking.
- Drip sends recorded: 0
