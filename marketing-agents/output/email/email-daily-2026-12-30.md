# Email Daily — 2026-12-30

Checked the deployed admin API on 2026-12-30. No email, drip run, or blast endpoint was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0
- Failures/bounces: **not exposed** by `/api/admin/drip-stats`
- Open/click rates: **not exposed** by the deployed API
- Pending users: **20**, all with `last_email_sent: 0`
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

Do not trigger the existing drip unchanged. Its templates include unavailable price-alert and price-data claims; rewrite and verify delivery before any catch-up send.

## Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **unavailable** — price tracking is down
- Delivery failures: **not determinable**; SMTP telemetry is not exposed
- Triggered alerts ever: **0**
- Current price status/recommendation fields: **not included**

## Subscriber Growth

- New subscribers today (ET): **0 visible**
- Sources for new subscribers today: **none**
- Unsubscribes today: **0 visible**; the endpoint has no unsubscribe-history feed
- Net: **0 visible**
- Total active: **8**
- Current source mix: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

## Watchlist Digest Prep

- Watchlist rows: **265**
- Users with watchlist items: **161** distinct users
- Rows with target prices: **0**
- Upcoming events within 14 days: **2**, belonging to **1** user
- Qualifying events: Phish at Madison Square Garden, New York — December 31, 2026 and January 1, 2027
- Price movement, target-price status, and purchase recommendations: **unavailable and omitted**
- Send-ready draft: [watchlist-digest-2026-12-30.md](watchlist-digest-2026-12-30.md)

## Subject Line & CTA A/B Test

No campaign was sent, so no live A/B test ran.

- Version A: `Your TicketScan watchlist has 2 upcoming events`
- Version B: `Two ticket dates on your list are coming up`
- Preview: `Phish is coming up at Madison Square Garden on December 31 and January 1.`
- Primary CTA: `View my watchlist` → `https://www.ticketscan.io/watchlist`
- Secondary CTA: `Find tickets` → `https://www.ticketscan.io`

The variants use an upcoming-event hook and avoid price urgency or unsupported product claims. Keep the primary CTA above the fold.

## Delivery Issue Escalation

1. Rewrite all five drip templates before any catch-up send; remove price-alert, price-history, buy/wait, and TicketScan price-savings claims.
2. Add timestamped SMTP failure, bounce, open, click, complaint, and unsubscribe reporting to the admin surface.
3. Keep the price-alert digest disabled until the product-status restriction is removed.

## Analytics Handoff

- Registered users: **284**; users today: **0**; users this week: **0**
- Watchlist rows: **265**; distinct users with watchlist items: **161**
- Active subscribers: **8**; new subscribers today: **0 visible**; unsubscribes today: **0 visible**
- Active alert rules: **0**; triggered alerts ever: **0**
- Drip emails sent ever: **0 recorded**
