# TicketScan Anomaly Alerts — 2026-12-31

## Critical

- **Price tracking remains down.** The API returned 50 historical rows, but the newest is from 2026-07-24 20:01 UTC. No current price, trend, alert, or buy-timing conclusion is valid.
- **Conversion telemetry is unverified.** GTM is present on six sampled routes, but the required signup, watchlist-add, comparison, and newsletter events were not found in frontend source.
- **Attribution is unavailable.** No UTM capture/persistence or admin traffic report was found.

## Operational

- Drip stats returned zero sent rows and 20 pending users, including users beyond scheduled drip windows. Check scheduler and delivery logs.
- One signup was recorded in the latest 24-hour window; there were zero watchlist additions and zero newsletter additions. Volume is too low to infer a growth trend.

