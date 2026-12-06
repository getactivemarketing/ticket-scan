# Email Daily — 2026-12-06

Data checked against the deployed admin API on 2026-12-06. The API exposes
lifetime drip totals and subscriber/alert listings, but not email opens,
clicks, bounces, or a dedicated 24-hour metrics endpoint.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0** recorded
- Failures: **Not exposed by the admin API**
- Lifetime `drip_emails_sent` rows: **0**
- Pending users returned by `/api/admin/drip-stats`: **20**
- Open rate / click rate: **Not available**

The empty lifetime stats, combined with 20 pending users (including users
past their scheduled day), is an escalation: inspect the drip runner and
Nodemailer logs before treating this as a low-volume day. No drip send was
triggered during this check.

## Price Alerts

- Alerts triggered (24h): **0**
- Events with drops: **None recorded**
- Delivery failures: **Not exposed by the admin API**
- Lifetime triggered alerts: **0**

Price tracking and price-alert functionality is currently down per
`marketing-agents/PRODUCT-STATUS.md`. Do not send a price-status digest or
describe the zero count as evidence that prices were stable.

## Subscriber Growth

- New subscribers today: **0**
- Sources today: **None**
- Unsubscribes today: **0 recorded**
- Net: **0**
- Total active: **8**
- Total rows including inactive: **8**

The subscriber endpoint returned eight active rows and no unsubscribed rows;
there is no separate unsubscribe-event log available through the admin API.

## Watchlist Digest Prep

There are **158 users with 261 saved watchlist items**. The original price
movement/recommendation format is not safe to use while price data is down.
The API returned one saved event scheduled for today:

- **An Evening with Lord Huron** — 2026-12-06 — GLC Live at 20 Monroe,
  Grand Rapids

No current price, price movement, or buy/wait recommendation is included.

### Digest copy ready for send

**Subject:** Your TicketScan Watchlist Update — {X} events saved

**Preview:** One of your saved events is coming up soon. Here’s the useful bit.

Hi {first_name},

Here’s today’s quick look at the events you saved on TicketScan:

**{Event name}** — {event date} — {venue}, {city}

TicketScan can help you find the event and the available places to buy. Before
checking out, compare the all-in total, confirm the delivery details, and be
wary of listings that do not clearly identify the seat or seller.

[View your watchlist](https://www.ticketscan.io/watchlist)

— The TicketScan team

**Fallback for users without an upcoming event:**

“Nothing on your saved list is happening in the next two weeks. When you’re
ready, open your watchlist to review event details and find where to buy.”

## Subject-Line and CTA Test

No email was sent today, so no live A/B test was started.

- **Subject A:** Your TicketScan Watchlist Update — {X} events saved
- **Subject B:** Your saved tickets, one quick check before you buy
- **Primary CTA:** View your watchlist
- **CTA destination:** `https://www.ticketscan.io/watchlist`

Recommendation for the next send: test A for clarity against B for a more
consumer-advice-oriented hook. Keep the CTA above the fold and avoid any
promise about price changes, alerts, recommendations, or historical data.

## Escalations / Handoffs

- **Engineering/email owner:** Investigate why the drip table has zero sends
  while 20 users are pending; check the scheduled runner and SMTP logs.
- **Analytics Agent:** Subscriber net growth is **0** today; active base is
  **8**. There were no recorded watchlist additions in the last 24 hours.
- **Product/engineering:** `/api/admin/alerts` returned an empty successful
  result today, but the product-status file says price tracking is down; do
  not interpret this as healthy alert delivery.
