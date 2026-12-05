## TicketScan Analytics Anomalies — 2026-12-05

- Measurement is incomplete: visitor, pageview, source, comparison, and conversion metrics are unavailable.
- GTM loads on all six sampled routes, but no explicit conversion events or UTM persistence were found.
- Price history is frozen at 2026-07-24; 0 price alerts are recorded. This is an operational outage, not a demand signal.
- Drip stats report 0 sends and 20 pending users, including users past the 30-day schedule threshold.
- Recent activity is low: no signups, watchlist additions, or newsletter subscriptions in the latest 24-hour window; one signup in the rolling seven-day window.

### Priority

Instrument first-party conversion events and UTM capture, then verify the drip cron/SMTP path. Do not optimize acquisition or claim price intelligence until those data gaps are closed.
