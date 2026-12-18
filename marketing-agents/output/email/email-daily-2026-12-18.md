# Email Daily — 2026-12-18

Checked the deployed admin API on 2026-12-18. No send or blast endpoint was
triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0
- Failures: **0 recorded**; the endpoint exposes send history but not SMTP
  failure or bounce telemetry.
- Campaign history is empty. The API returned 20 pending users, all with
  `last_email_sent: 0`.
- Do not run the existing drip unchanged: its E2/E3/E5 copy promotes price
  alerts, price data, or savings reports, which are currently unavailable.

## Price Alerts

- Alerts triggered (24h): **0**
- Events with drops: **none**
- Delivery failures: **0 recorded**; there were no triggered alerts to send.
- The alert endpoint returned 0 total alerts. Price movement and
  buy/wait/recommendation fields are intentionally not populated in the
  digest.

## Subscriber Growth

- New subscribers today (ET): **0**
- Sources for new subscribers: **none**
- Unsubscribes today: **0 visible**; the admin endpoint does not provide an
  unsubscribe history feed.
- Net: **0**
- Total active: **8**
- Current source mix: site-footer 4, onsales 1, homepage 1, test 1,
  api-test 1.

## Watchlist Digest Prep

- Watchlist items: **263**
- Users with watchlist items: **160**
- Upcoming events within 14 days: **1**, belonging to **1** user.
- The only upcoming item is Phish at Madison Square Garden, New York, on
  2027-01-01.
- No current price status, price movement, target-price status, or purchase
  recommendation is available. See the send-ready draft at
  `marketing-agents/output/email/watchlist-digest-2026-12-18.md`.

## Subject-Line and CTA Variants

For the upcoming-event digest:

- Version A: **Your TicketScan watchlist has an upcoming event**
- Version B: **One event on your watchlist is coming up**
- Primary CTA: **View your watchlist** → `https://ticketscan.io/watchlist`
- Secondary CTA: **See where to buy** → `https://ticketscan.io`

The variants use an upcoming-event hook, not price urgency. No A/B test was
sent because the eligible audience is one user.

## Escalation

1. Repair or replace the drip templates before enabling the scheduled run.
2. Add SMTP delivery, bounce, open, and click telemetry to the admin report.
3. Keep price-alert and price-recommendation language out of customer email
   until the product-status restriction is removed.

