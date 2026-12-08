## TicketScan Analytics Anomalies — 2026-12-08

1. **Admin authentication failure:** all nine deployed admin endpoints returned HTTP 401 with the documented key, preventing today’s metrics pull.
2. **Price tracking remains down:** the last successful snapshot had no price-history record after 2026-07-24; public price or alert claims remain prohibited.
3. **Analytics coverage gap:** visitor, pageview, bounce-rate, source, UTM, and comparison metrics are not exposed.
4. **Conversion instrumentation gap:** GTM is present on live samples, but explicit conversion events are absent or unverified.
5. **Drip telemetry gap:** the last successful response reported 0 sent rows and 20 pending users; delivery status is unknown.

### Owner / next action

Restore admin API access first. Then rerun the full endpoint pull, validate the four conversion events interactively, and investigate drip execution and price-history ingestion.

