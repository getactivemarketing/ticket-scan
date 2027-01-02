# Email Daily — 2027-01-02

Checked the deployed admin API on 2027-01-02. No email, drip run, or blast endpoint was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0
- Failures/bounces: **not exposed** by `/api/admin/drip-stats`
- Open/click rates: **not exposed** by the deployed API
- Pending users: **20**, all with `last_email_sent: 0`
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

Do not trigger the existing drip unchanged. Its current templates contain price-alert, price-data, and savings-report claims that are unavailable while TicketScan price tracking is down.

## Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **unavailable** — price tracking is down
- Delivery failures: **not determinable**; SMTP telemetry is not exposed
- Triggered alerts ever: **0**
- Current price status/recommendation fields: **not included**

The alerts endpoint returned HTTP 200 with an empty list. This is not evidence that a price-monitoring run succeeded; the product-status restriction remains in force.

## Subscriber Growth

- New subscribers today (ET): **0 visible**
- Sources for new subscribers today: **none**
- Unsubscribes today: **0 visible**; the endpoint has no unsubscribe-history feed
- Net: **0 visible**
- Total active: **8**
- Current active source mix: site-footer 4, onsales 1, homepage 1, test 1, api-test 1

## Watchlist Digest Prep

- Watchlist rows: **265**
- Distinct users with watchlist items: **not exposed as a direct metric**; the admin response was used for digest qualification
- Rows with target prices: **0**
- Upcoming events within 14 days (Jan. 2–16, inclusive): **1**, belonging to **1** user
- Qualifying event: Toronto Maple Leafs vs. Pittsburgh Penguins — Jan. 16, 2027 — Scotiabank Arena, Toronto
- Price movement, target-price status, and purchase recommendations: **unavailable and omitted**
- Send-ready draft: [watchlist-digest-2027-01-02.md](watchlist-digest-2027-01-02.md)

## Subject Line & CTA A/B Test

No campaign was sent, so no live A/B test ran.

- Version A: `Your TicketScan watchlist has an upcoming event`
- Version B: `One event on your watchlist is coming up`
- Preview: `The Maple Leafs–Penguins game at Scotiabank Arena is on January 16.`
- Primary CTA: `View my watchlist` → `https://www.ticketscan.io/watchlist`
- Secondary CTA: `Find tickets` → `https://www.ticketscan.io`

The variants use an upcoming-event hook and avoid price urgency or unsupported product claims. Keep the primary CTA above the fold.

## Delivery Issue Escalation

1. Rewrite all five drip templates before any catch-up send; remove price-alert, price-history, buy/wait, and TicketScan price-savings claims.
2. Add timestamped SMTP failure, bounce, open, click, complaint, and unsubscribe reporting to the admin surface.
3. Keep the price-alert digest disabled until the product-status restriction is removed.

## Analytics Handoff

- Registered users: **285**; users today: **0**; users this week: **1**
- Watchlist rows: **265**; rows with target prices: **0**
- Active subscribers: **8**; new subscribers today: **0 visible**; unsubscribes today: **0 visible**
- Triggered alerts ever: **0**
- Drip emails sent ever: **0 recorded**
