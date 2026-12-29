## Email Daily — 2026-12-29

Data checked against the deployed admin API on 2026-12-29. The report uses the API's available aggregate data; it does not infer delivery, opens, clicks, or price movement.

### Drip Campaign

- Emails sent (24h): 0 recorded
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures/bounces: Not instrumented by the admin endpoint
- Open rates/click rates: Not instrumented by the admin endpoint
- Pending users shown by API: 20 (the endpoint returns the first 20 pending users)

### Price Alerts

- Alerts triggered (24h): 0 recorded
- Total alerts in the system: 0
- Events with drops: None recorded
- Delivery failures: Not applicable; no alerts are recorded

Price tracking remains down per PRODUCT-STATUS.md. Do not send copy claiming price changes, price history, target-price alerts, or buy/wait recommendations.

### Subscriber Growth

- New subscribers today: 0
- Source breakdown today: None
- Unsubscribes today: 0 observed in the returned subscriber records
- Net: 0
- Total active: 8
- Total subscribers: 8

### Watchlist Digest Readiness

- Total watchlist items: 265
- Events within 14 days (2026-12-29 through 2027-01-12): 2
- Users needing an imminent-event digest block: 1
- Upcoming items: Phish — 2026-12-31, Madison Square Garden, New York; Phish — 2027-01-01, Madison Square Garden, New York
- Price status/recommendation: Unavailable because price tracking is down

Digest copy is in `email-watchlist-digest-2026-12-29.md`.

### Subject-Line A/B Test

- Version A: `Your TicketScan watchlist: 2 Phish dates are almost here`
- Version B: `Two nights at MSG — your TicketScan watchlist update`
- Recommended test: Version A for clear utility and urgency; Version B as the curiosity-led variant

### CTA Review

- Primary CTA: `View your watchlist`
- Destination: `https://www.ticketscan.io/watchlist`
- Supporting CTA: `Find tickets for Phish`
- Destination pattern: `https://www.ticketscan.io/event/[event_id]`
- Keep the CTA above the fold. Avoid “see the price drop,” “set a price alert,” and buy/wait language while price tracking is unavailable.

### Escalation

The drip endpoint reports zero sent records while returning 20 pending users, including users old enough for multiple scheduled emails. Investigate the scheduled drip job and mail transport before triggering a send. Open/click and bounce monitoring should also be added before performance optimization.
