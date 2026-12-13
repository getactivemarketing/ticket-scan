# Email Daily — 2026-12-13

Checked the deployed admin API on 2026-12-13. No send endpoint was triggered.

## Drip Campaign

- Emails sent (24h): 0 recorded; the deployed stats endpoint has no send rows
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures and bounces: not exposed by `/api/admin/drip-stats`
- Open and click rates: not exposed by the deployed API
- Pending users: 20 returned; all show `last_email_sent: 0`
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

**Escalation:** Do not trigger `/api/admin/drip-run`. It performs real sends,
has no dry-run mode, and the existing campaign brief includes unavailable
price-alert and price-data claims. Rewrite and approve the five templates before
any catch-up send.

## Price Alerts

- Alerts triggered (24h): 0 recorded; the endpoint reports 0 triggered alerts ever
- Events with drops: unavailable — TicketScan price tracking is down
- Delivery failures: not determinable; no alert rows exist and SMTP telemetry is not exposed
- Active alert rules: 0

Public or customer-facing email must not promise price tracking, price history,
price-drop alerts, target alerts, buy/wait recommendations, or TicketScan price
statistics.

## Subscriber Growth

- New subscribers today: 0 visible
- Source breakdown today: none
- Unsubscribes today: 0 visible; all 8 returned subscriber records are active and have no unsubscribe timestamp
- Net: 0 visible
- Total active: 8
- All-time active source mix: site-footer 4, api-test 1, homepage 1, onsales 1, test 1

## Watchlist Digest Readiness

- Watchlist rows: 262
- Events from 2026-12-13 through 2026-12-27: 0 across 0 recipients
- Next future watchlist event: Toronto Maple Leafs vs. Pittsburgh Penguins — Jan. 16, 2027 — Scotiabank Arena, Toronto
- Personalization available: event name, date, venue, and city
- Price status and recommendation changes: unavailable; no price claims included
- Digest content: [watchlist-digest-2026-12-13.md](watchlist-digest-2026-12-13.md)
- Status: prepared for review, not sent; today has no qualifying recipients

## Subject Line & CTA A/B Test

No campaign was sent, so no live A/B test ran.

- Version A: `Your TicketScan watchlist — [X] events coming up`
- Version B: `Your next ticket dates, in one quick scan`
- Preview: `[X] events on your list are coming up soon. Here are the dates and venues.`
- Primary CTA: `View my watchlist` → `https://www.ticketscan.io/watchlist`
- CTA review: clear, above the fold, and points to the watchlist page. Do not use a price-alert or “buy now” CTA while tracking is unavailable.

## Delivery Issue Escalation

1. The drip campaign has 0 recorded sends and no delivery telemetry.
2. Rewrite all five drip templates before any catch-up send; remove price-alert,
   price-history, buy/wait, and TicketScan price-savings claims.
3. Add timestamped SMTP failure, bounce, open, and click reporting.
4. No digest send is warranted today because there are no events in the 14-day window.

## Analytics Handoff

- Registered users: 282; users today: 0; users this week: 3
- Watchlist rows: 262
- Active subscribers: 8; new subscribers today: 0 visible; unsubscribes today: 0 visible
- Active alert rules: 0; triggered alerts ever: 0
- Drip emails sent ever: 0 recorded
