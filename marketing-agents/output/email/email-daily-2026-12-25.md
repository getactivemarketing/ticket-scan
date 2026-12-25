# Email Daily — 2026-12-25

Checked the deployed admin API on 2026-12-25. No send or blast endpoint was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0
- Failures/bounces: **not exposed** by `/api/admin/drip-stats`
- Open/click rates: **not exposed** by the deployed API
- Pending users: **20**, all with `last_email_sent: 0`
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

Do not trigger the existing drip unchanged. Its current templates include price-alert, price-data, and savings-report claims that are unavailable while TicketScan price tracking is down.

## Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **unavailable** — price tracking is down
- Delivery failures: **not determinable**; no alert rows exist and SMTP telemetry is not exposed
- Triggered alerts ever: **0**
- Current price status/recommendation fields: **not included**

## Subscriber Growth

- New subscribers today (ET): **0 visible**
- Sources for new subscribers: **none**
- Unsubscribes today: **0 visible**; the endpoint provides no unsubscribe-history feed
- Net: **0 visible**
- Total active: **8**
- Current source mix: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

## Watchlist Digest Prep

- Watchlist rows: **265**
- Users with watchlist items: **161** (distinct users in the full admin watchlist response; recipient-level digest prepared only for the qualifying upcoming event)
- Upcoming events within 14 days: **2**, belonging to **1** user
- Qualifying events: Phish at Madison Square Garden, New York — Dec. 31, 2026 and Jan. 1, 2027
- Price movement, target-price status, and buy/wait recommendation: **unavailable** and intentionally omitted
- Send-ready draft: [watchlist-digest-2026-12-25.md](watchlist-digest-2026-12-25.md)

## Subject Line & CTA A/B Test

No campaign was sent, so no live A/B test ran.

- Version A: `Your TicketScan watchlist has 2 upcoming events`
- Version B: `Two ticket dates on your list are coming up`
- Preview: `Phish is coming up at Madison Square Garden on Dec. 31 and Jan. 1.`
- Primary CTA: `View my watchlist` → `https://www.ticketscan.io/watchlist`
- Secondary CTA: `Find tickets` → `https://www.ticketscan.io`

The variants use an upcoming-event hook, not price urgency. Keep the primary CTA above the fold and do not use price-alert, price-history, or buy-now language.

## Delivery Issue Escalation

1. Rewrite all five drip templates before any catch-up send; remove price-alert, price-history, buy/wait, and TicketScan price-savings claims.
2. Add timestamped SMTP failure, bounce, open, and click reporting to the admin surface.
3. Keep the price-alert digest disabled until the product-status restriction is removed.

## Analytics Handoff

- Registered users: **284**; users today: **0**; users this week: **1**
- Watchlist rows: **265**
- Active subscribers: **8**; new subscribers today: **0 visible**; unsubscribes today: **0 visible**
- Active alert rules: **0**; triggered alerts ever: **0**
- Drip emails sent ever: **0 recorded**
