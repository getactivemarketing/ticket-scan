## Email Daily — 2026-12-03

Snapshot taken from the deployed admin API on 2026-12-03 (Eastern Time).

### Drip Campaign

- Emails sent (24h): 0 recorded
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures: Not exposed by the endpoint
- Campaign state: `/api/admin/drip-stats` returned no send records and 20 pending users. Several are past the 30-day schedule, so the drip appears inactive or unrecorded.
- Opens/clicks: Not tracked or exposed by the current admin API
- Escalation: Do not run the drip manually while the existing copy still promotes unavailable price-alert functionality.

### Price Alerts

- Alerts triggered (24h): 0 recorded
- Events with drops: None
- Delivery failures: Not exposed
- `/api/admin/alerts` returned HTTP 200 with an empty result (`total: 0`).
- Product-status note: price tracking, price history, recommendations, and price alerts are down. Public email must not mention them.

### Subscriber Growth

- New subscribers today: 0
- Sources for new subscribers today: None
- Unsubscribes today: 0 visible
- Net: 0
- Total active: 8
- Source mix, all active subscribers: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

### Watchlist Digest — Draft, Not Sent

The admin watchlist contains 261 items across users. Five upcoming events were found; the API does not provide a ready-made recipient-level digest, so this is a merge-ready template for the send system rather than a broadcast. Price fields, movement, alerts, and recommendations are intentionally omitted.

**Subject:** Your TicketScan watchlist update — {{upcoming_count}} upcoming events

**Preview:** Your next events are on the calendar. Review the details, onsale information, and venue guidance before you buy.

Hi {{first_name}},

Here’s today’s update on your TicketScan watchlist:

{{#each upcoming_events}}
📅 **{{event_name}}** — {{event_date}} at {{venue}}, {{city}}.
{{/each}}

TicketScan helps you find event details, onsale information, buying links, and venue guidance. Before checkout, compare the all-in total, inspect fees, and beware of speculative listings.

**CTA:** View your watchlist

**Destination:** `https://www.ticketscan.io/watchlist`

**Send status:** Draft only. No digest was sent by this run.

### Upcoming Watchlist Events Found

- An Evening with Lord Huron — December 6, 2026 — GLC Live at 20 Monroe, Grand Rapids
- Toronto Maple Leafs vs. Pittsburgh Penguins — January 16, 2027 — Scotiabank Arena, Toronto
- CHVRCHES LIVE 2027 — February 25, 2027 — The Salt Shed Indoors (Shed), Chicago
- Deftones - North American Tour 2027 — June 6, 2027 — Truliant Amphitheater, Charlotte
- P!NK Live At Sphere — October 6, 2027 — Sphere, Las Vegas

### Subject-Line A/B Variants

- **A — Personalization:** Your TicketScan watchlist update — {{upcoming_count}} upcoming events
- **B — Calendar urgency:** Your next TicketScan event is {{next_event_date}}
- **Recommended test:** B when a recipient has an upcoming event; otherwise use A.

### CTA Review

- Primary CTA: “View your watchlist”
- Destination: `/watchlist`
- Keep above the fold.
- Do not use “Set a price alert,” “See the price drop,” or buy/wait language while price tracking is down.

### Delivery Issue Escalation

1. Investigate why `/api/admin/drip-stats` has no send records despite 20 pending users, including users beyond the scheduled 30-day window.
2. Add delivery-failure, bounce, open, and click telemetry before reporting those metrics.
3. Audit and revise the five existing drip messages before re-enabling sends; the current campaign includes unavailable price-alert claims.

### Analytics Handoff

- Total users: 279
- Users today: 1
- Active subscribers: 8
- New subscribers today: 0
- Watchlist items: 261 total; this is a usage count, not a count of events with working price tracking.
- Upcoming watchlist events: 5
- Drip sends recorded: 0
- Triggered alerts recorded: 0
