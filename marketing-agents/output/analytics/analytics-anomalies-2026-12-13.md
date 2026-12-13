## TicketScan Analytics Anomalies — 2026-12-13

### High priority

- **Live route failure:** `https://www.ticketscan.io/onsale` returned HTTP 404 during the daily route check. GTM markup is present in the 404 response, but users cannot reach the intended page.
- **Conversion telemetry absent:** No explicit signup, watchlist-add, comparison, or newsletter event dispatch was found in the frontend source. GTM container presence alone is insufficient evidence of conversion tracking.

### Ongoing data gaps

- Unique visitors, pageviews, bounce rate, traffic sources, UTM dimensions, and comparison counts are not available from the deployed admin API.
- Price tracking remains down. The API contains 202 historical records, newest 2026-07-24 20:01 UTC, with zero triggered alerts. This is an internal operational finding only; do not turn it into public product copy.
- Drip stats show zero sends. The endpoint exposes only the first 20 pending users, and that list includes users more than 30 days after signup; investigate scheduler and SMTP delivery.

### Activity note

- The last 24-hour window had 0 signups, 0 watchlist additions, and 0 newsletter subscriptions. The seven-day window had 3 signups and 1 watchlist addition, so the current sample is too small for a growth conclusion.
