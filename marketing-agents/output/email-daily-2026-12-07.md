# Email Daily — 2026-12-07

Source: live admin API checks at approximately 2026-12-07 (America/New_York). No email sends or campaign triggers were initiated.

## Drip Campaign

- Emails sent (24h): **0 recorded**. `/api/admin/drip-stats` returned an empty send ledger.
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0 recorded**.
- Failures: **Not exposed by the endpoint**. The empty ledger means delivery cannot be verified.
- Pending users shown by the endpoint: **20** (the endpoint caps this list at 20); the platform has **280 total users**.
- Schedule remains E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30.

### Escalation

The drip campaign needs an operational check. There are no rows in `drip_emails_sent`, including for users old enough to qualify, and the stats endpoint does not expose SMTP failures, bounces, opens, or clicks. Check the scheduled runner, SMTP logs, and Nodemailer configuration before sending a campaign blast. Existing drip copy also references price alerts, which are currently unavailable and should be revised before use.

## Price Alerts

- Alerts triggered (24h): **0**; live admin stats report **0 total triggered alerts**.
- Events with drops: **None / not measurable**. Price tracking is down and must not be represented as stable pricing.
- Delivery failures: **Not observable** through the current admin endpoints.

This report intentionally does not prepare price movement, target-price, buy/wait/hold, or “set an alert” copy.

## Subscriber Growth

- New subscribers today: **0** observed. The newest active subscription is dated 2026-11-10.
- Source breakdown for new subscribers today: **none**.
- Unsubscribes today: **0 observed**.
- Net: **0**.
- Total active: **8**.
- Total rows, active and inactive: **8**.

## Watchlist Digest Prep

Live admin data: **261 watchlist items across 158 users**. No saved events have event dates between 2026-12-07 and 2026-12-21, so there is no verified 14-day urgency segment today.

Because price tracking is unavailable, use an event-focused digest only. Do not include current price, price direction, recommendations, target alerts, or price-history claims.

### Ready-to-send template

**Subject:** Your TicketScan watchlist — upcoming event check-in

**Preview:** Your saved events are in one place. Check dates, venues, and official ticket links.

Hi [Name],

Here’s a quick check-in on the events you saved in TicketScan.

**Your watchlist:** [X] events

TicketScan can help you review event dates, venue details, onsale or presale timing when available, and where to buy. Before checkout, compare the all-in total, confirm the delivery method, and watch for speculative listings.

No saved events are currently within the next 14 days, so there’s no artificial countdown to manufacture. When you’re ready, open your watchlist to review the latest event details and ticket links.

**CTA:** View your watchlist

— TicketScan

### Personalization notes

- Use the user’s saved event count and event name, venue, city, and date from the watchlist record.
- If a verified onsale or presale timestamp is available, add it as an event fact.
- If no event-specific update exists, omit the event rather than padding the email.
- Do not describe watchlist items as “events being price-tracked.”

## Subject Line / CTA Test

No email was sent today, so this is a queued A/B test for the next eligible event digest:

- **A:** Your TicketScan watchlist — upcoming event check-in
- **B:** The ticket details worth checking before checkout

Primary CTA for both: **View your watchlist** → `/watchlist`. Keep it above the fold. Test one subject variant per recipient cohort; do not run an A/B test on the eight-person newsletter list unless volume increases.

## Analytics Handoff

- Subscriber total: **8 active**; net change today: **0**.
- Signup total: **280 users**; one new user was recorded today, but that is not a newsletter subscription.
- Watchlist total: **261 items** across **158 users**.
- Recommended instrumentation: drip send attempts, SMTP result, bounce/unsubscribe events, opens, clicks, and CTA destination tracking.
