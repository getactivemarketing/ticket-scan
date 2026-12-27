## TicketScan Anomaly Alerts — 2026-12-27

### P0 — Conversion telemetry is not reportable

GTM markup loads, but signup, watchlist-add, newsletter, and comparison conversion events are not implemented in the frontend source. Visitor, page, source, UTM, and bounce-rate data are also absent from the admin reporting surface.

### P1 — Drip delivery is not evidenced

The live drip endpoint returned zero sent-stat rows and 20 pending users. This may be a delivery/scheduler problem rather than an analytics problem; verify cron execution, SMTP credentials, and error logging.

### P1 — Price data remains stale

The live price-history endpoint returns 202 rows, newest at 2026-07-24 20:01 UTC. Do not use price-history, price-trend, or price-alert metrics in public copy.

### P2 — One sampled venue URL is broken

`https://www.ticketscan.io/venues/madison-square-garden` returned HTTP 404 during the route spot-check. The GTM container was still present in the error document. Confirm the canonical venue slug and add the correct route to the next SEO smoke test.
