## Email Daily — 2026-12-28

Pulled from the production admin API on 2026-12-28. No sends were triggered. The
price-dependent portions of the historical brief are intentionally omitted:
TicketScan's price tracking, price history, recommendations, and price alerts
are currently unavailable.

### Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: **E1: 0 · E2: 0 · E3: 0 · E4: 0 · E5: 0** (`stats: []`)
- Failures: **Not measurable** — the endpoint exposes no delivery-failure or
  bounce telemetry.
- Pending users returned: **20**, all with `last_email_sent: 0` in the visible
  response. The endpoint may cap the pending-user list, so this is not a full
  backlog count.
- Important operational issue: the campaign appears to have no recorded sends,
  despite users being past scheduled day thresholds. Escalate to the backend/
  operations owner before relying on the drip campaign.

### Price Alerts

- Alerts triggered (24h): **Not measurable**. `/api/admin/alerts` returned an
  empty result, but does not provide a 24-hour filter or delivery telemetry.
- Events with drops: **N/A — price tracking is down.**
- Delivery failures: **Not measurable**.
- Current aggregate counters: `activeAlerts: 0`, `triggeredAlerts: 0`.

Do not send copy promising price movement, price history, target-price alerts,
or buy/wait recommendations.

### Subscriber Growth

- New subscribers in the last 24 hours: **0 observed**. The current subscriber
  list has no signup dated 2026-12-27 or 2026-12-28.
- Source breakdown for current active list: **site-footer: 4 · onsales: 1 ·
  homepage: 1 · test: 1 · api-test: 1**.
- Unsubscribes in the last 24 hours: **0 observed**. The endpoint exposes
  current state, not an unsubscribe event log.
- Net observed growth: **0**
- Total active subscribers: **8**

### Watchlist Digest — Ready for Send

The production watchlist contains **7 future event items across 6 users**.
There is one event within the next 14 days. Since current prices are not
available, use event timing and venue information only.

#### Recipient: `jrconboy@gmail.com`

Subject: Your TicketScan Watchlist — 2 New Year's events in New York

Preview: Two Phish dates are on your watchlist. Check the venue and onsale
details before the calendar flips.

Hi there,

Here are the events on your TicketScan watchlist:

- **Phish** — December 31, 2026 — Madison Square Garden, New York
- **Phish** — January 1, 2027 — Madison Square Garden, New York

TicketScan can help you find the event and the official places to buy. Before
checkout, compare the all-in total, confirm the ticket type, and watch for
speculative listings.

**CTA:** View your watchlist

#### Recipient: `peterjhma@gmail.com`

Subject: Your TicketScan Watchlist — Maple Leafs vs. Penguins

Preview: Your Toronto hockey event is coming up on January 16.

Hi there,

- **Toronto Maple Leafs vs. Pittsburgh Penguins** — January 16, 2027 —
  Scotiabank Arena, Toronto

Open the event page for current onsale details and buying links. As always,
compare the final, all-in price before paying.

**CTA:** View event details

#### Recipient: `lancelac@gmail.com`

Subject: Your TicketScan Watchlist — CHVRCHES in Chicago

Preview: CHVRCHES LIVE 2027 is on your February calendar.

Hi there,

- **CHVRCHES LIVE 2027** — February 25, 2027 — The Salt Shed Indoors (Shed),
  Chicago

Check the venue guide for seating and arrival tips, then use the event page to
review official buying options.

**CTA:** View event details

#### Recipient: `mik.lisa.jenkins@gmail.com`

Subject: Your TicketScan Watchlist — The Dead South in Silver Spring

Preview: Your April 19 event is saved in TicketScan.

Hi there,

- **THE DEAD SOUTH SILENCE, PLEASE TOUR 2027** — April 19, 2027 — The Fillmore
  Silver Spring, Silver Spring

Use TicketScan to find the event and available buying links. Check the final
all-in total and ticket restrictions before checkout.

**CTA:** View event details

#### Recipient: `aaronmanukas@gmail.com`

Subject: Your TicketScan Watchlist — Deftones in Charlotte

Preview: Your June 6, 2027 event is saved.

Hi there,

- **Deftones — North American Tour 2027** — June 6, 2027 — Truliant
  Amphitheater, Charlotte

Review the event page for onsale information and buying links. A low-looking
listing is not a bargain if fees appear only at the last step.

**CTA:** View event details

#### Recipient: `ckaug70@gmail.com`

Subject: Your TicketScan Watchlist — P!NK at Sphere

Preview: Your Las Vegas event is saved for October 6, 2027.

Hi there,

- **P!NK Live At Sphere** — October 6, 2027 — Sphere, Las Vegas

Check the venue guide for practical seating information and use the event page
for official buying options.

**CTA:** View event details

### Subject Line / CTA A/B Tests

No live A/B test was launched because the current email system exposes no
experiment assignment or performance telemetry.

Recommended variants for the next manually approved digest:

- Version A: `Your TicketScan Watchlist — [X] events saved`
- Version B: `Your next [event/venue] night is on the calendar`
- Primary CTA A: `View your watchlist`
- Primary CTA B: `View event details`

Keep the CTA above the fold and link it to the relevant TicketScan event or
watchlist page. Do not use “prices moved,” “buy now,” “set an alert,” or similar
claims until the product-status restriction is cleared.

### Escalations

1. **High:** Investigate why `/api/admin/drip-stats` reports no sent rows while
   pending users have passed the Day 3–30 schedule.
2. **High:** Repair or instrument drip delivery failures, bounces, opens, and
   clicks; they are not currently measurable.
3. **High:** Do not send price-alert or price-recommendation emails while price
   tracking is down.
4. **Analytics handoff:** Subscriber total is 8; observed 24-hour net growth is
   0. Watchlist audience for this digest is 6 users / 7 future events.
