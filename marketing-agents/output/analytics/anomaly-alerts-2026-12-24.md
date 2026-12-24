## TicketScan Anomaly Alerts — 2026-12-24

- **P0 — Price data outage persists:** 202 price-history rows exist, but the newest is 2026-07-24 20:01 UTC. Triggered alerts remain at 0. Keep all price-tracking and price-alert claims out of public copy.
- **P1 — Drip campaign reporting gap:** No sent-email rows were returned; 20 users are pending in the endpoint sample, with `last_email_sent: 0`. Check cron, SMTP, and insert logging.
- **P1 — Conversion measurement gap:** GTM is present on all seven sampled live routes, but signup, watchlist, comparison, and newsletter events have no frontend `dataLayer.push` instrumentation.
- **P1 — Analytics reporting gap:** The admin API exposes no visitor, source/medium, UTM, pageview, bounce-rate, or comparison-run aggregates.
- **Low-volume note:** No signup or watchlist activity was recorded in the 2026-12-24 UTC bucket; treat as insufficient sample size, not a confirmed demand change.
