# TicketScan Analytics Anomalies — 2026-12-30

- **High:** Visitor, pageview, bounce-rate, traffic-source, UTM, and price-comparison metrics are unavailable.
- **High:** GTM loads, but signup, watchlist-add, comparison, and newsletter conversion events are not instrumented.
- **High:** Price history is stale: newest record is 2026-07-24; alerts returned zero rows. Public marketing must not claim price tracking, alerts, trends, or buy timing.
- **High:** Drip stats show no sent rows and pending users with `last_email_sent: 0`; investigate before any manual send.
- **Medium:** Newest exposed activity is a Dec. 21 watchlist save, so recent product activity is sparse in the server-side feed. Anonymous traffic is not measured.
