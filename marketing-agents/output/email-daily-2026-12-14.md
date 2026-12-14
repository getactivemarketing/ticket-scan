## Email Daily — 2026-12-14

Data checked against the deployed admin API on 2026-12-14. All requested
read-only endpoints returned HTTP 200 with the current admin key. The API
does not expose opens, clicks, bounces, complaints, or SMTP delivery logs.

### Drip Campaign

- Emails sent (24h): **0 recorded**; `/api/admin/drip-stats` returned no sent rows.
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0** recorded.
- Pending users: **20**. Based on the endpoint's signup-age fields, 20 are at
  least E1-eligible, 18 are at least E2-eligible, 16 are at least E3-eligible,
  15 are at least E4-eligible, and 11 are at least E5-eligible; this is an
  eligibility estimate, not a send count.
- Failures/bounces: **Unknown**. No failure or bounce telemetry is exposed.
- Action: **Do not run `/api/admin/drip-run`.** The existing sequence includes
  price-alert and price-data claims that are not currently supportable. It also
  should not be sent until consent, suppression, unsubscribe, idempotency, and
  delivery logging are verified.

### Price Alerts

- Alerts triggered (24h): **0 recorded**; `/api/admin/alerts` returned `total: 0`.
- Events with drops: **None recorded**.
- Delivery failures: **Unknown**. No delivery-failure telemetry is exposed.
- Operational note: price tracking remains down. No price movement, target,
  recommendation, alert, or price-history copy is prepared for recipients.

### Subscriber Growth

- New subscribers today: **0**.
- Sources today: **None**.
- Unsubscribes today: **0 recorded**. All 8 returned subscribers are active
  and have no unsubscribe timestamp.
- Net: **+0**.
- Total active: **8**.
- Active-source breakdown: site-footer 4; onsales 1; homepage 1; test 1;
  api-test 1.

### Platform Context

- Total users: **282**.
- New users today: **0**.
- Watchlist items: **262**. These are saved event records, not price-tracked
  events.
- Active alerts: **0**.
- Triggered alerts: **0**.

### Watchlist Digest

No saved event is within 14 days of 2026-12-14. Four saved events are later:

- Toronto Maple Leafs vs. Pittsburgh Penguins — January 16, 2027 — Scotiabank Arena, Toronto
- CHVRCHES LIVE 2027 — February 25, 2027 — The Salt Shed Indoors (Shed), Chicago
- Deftones — North American Tour 2027 — June 6, 2027 — Truliant Amphitheater, Charlotte
- P!NK Live At Sphere — October 6, 2027 — Sphere, Las Vegas

No personalized digest block is approved for automatic send today. A safe
send-ready template and subject variants are in
`watchlist-digest-2026-12-14.md`.

### Subject-Line and CTA Test

No send is approved today, so no live A/B test was run. Safe draft variants
for the next qualifying watchlist digest:

- A: **Your TicketScan watchlist: events on your radar**
- B: **Your saved events, in one quick check**

Recommended winner: **A**. It is specific and useful without implying price
movement or automated alerts.

Primary CTA: **View your watchlist** → `https://www.ticketscan.io/watchlist`

### Delivery Issue Escalation

Escalate to engineering before enabling sends:

1. Add SMTP failure, bounce, complaint, and unsubscribe logging to an
   admin-visible store or reporting endpoint.
2. Add open and click instrumentation before evaluating subject-line or CTA
   tests.
3. Add recipient-level consent, suppression, eligibility, and idempotent send
   records.
4. Rewrite the five drip emails and review every claim against
   `marketing-agents/PRODUCT-STATUS.md`.

### Analytics Handoff

Agent 7: **282** total users, **0** users today, **262** watchlist items,
**8** active newsletter subscribers, **0** subscriber growth today, **0**
recorded drip sends, **20** pending drip users, and **0** recorded price
alerts. No event is within the next 14 days; four saved events are future
2027 events.
