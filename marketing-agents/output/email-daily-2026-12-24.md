## Email Daily — 2026-12-24

Live checks run against the production admin API on 2026-12-24 (UTC).

### Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0** recorded
- Failures/bounces: **Not exposed by the admin API**
- Open and click rates: **Not available**; the current stats endpoint records sends only
- Pending users: **20** are shown by `/api/admin/drip-stats`

The stats endpoint returned an empty campaign history. Do not trigger the existing drip today: its email copy still promotes price alerts and price-based savings claims, which are not currently true.

### Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **None recorded**
- Delivery failures: **Not separately exposed**
- All-time admin alert count: **0**

Price tracking and alert delivery are down. No price movement, target-price status, or buy/wait recommendation is included in the digest below.

### Subscriber Growth

- New subscribers today: **0**
- New-subscriber source breakdown: **None today**
- Unsubscribes today: **0 recorded**
- Net: **0**
- Total active: **8**
- Active subscriber source mix: site-footer **4**, onsales **1**, homepage **1**, test **1**, api-test **1**

### Watchlist Digest Prep

The admin watchlist contains **265** items. **2** upcoming events are within the next 14 days; **0** watchlist items have a target price. Because current price data is unavailable, this is a date-and-event reminder only.

#### Send-ready copy

**Subject:** Your TicketScan watchlist: 2 events coming up

**Preview:** Two dates are getting close. Here’s the quick check-in.

Hi there,

Here’s today’s watchlist check-in:

- **Phish** — December 31, Madison Square Garden, New York
- **Phish** — January 1, Madison Square Garden, New York

TicketScan can still help you find the event and compare where tickets are available. Before buying, check the final all-in price, including fees, and make sure the listing is for the right date.

[CTA: View your watchlist](https://www.ticketscan.io/watchlist)

Good luck out there—and may your fees be less surprising than the encore.

— TicketScan

**Send status:** Hold until the production email template is reviewed. The live digest should not include price movement, target-price, or buy/wait language.

### Subject Line / CTA Test

No live A/B test was run because the API exposes no send, open, or click instrumentation and today’s drip run is being held.

- Version A: **Your TicketScan watchlist: 2 events coming up**
- Version B: **Two dates on your radar—quick TicketScan check-in**
- Primary CTA: **View your watchlist** → `https://www.ticketscan.io/watchlist`

The CTA is clear and action-oriented. Confirm the logged-in experience before sending broadly.

### Delivery Issue Escalation

1. **Urgent:** Update the five existing drip emails to remove price-alert, price-history, and buy-timing claims before the next scheduled run.
2. Add delivery, bounce, open, and click telemetry to the admin reporting path; these metrics cannot currently be verified.
3. Keep the price-alert digest disabled until the upstream price sources and alert pipeline are restored.

### Analytics Handoff

- 0 new newsletter subscribers today; active base remains 8.
- 0 drip sends and 0 alerts were recorded in the live admin endpoints.
- 265 total watchlist items; 2 upcoming within 14 days; 0 with target prices.
