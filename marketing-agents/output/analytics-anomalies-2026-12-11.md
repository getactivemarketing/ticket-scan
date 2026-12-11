## TicketScan Analytics Anomalies — 2026-12-11

1. Price-history ingestion remains stale: 202 records exist, with the latest checked at 2026-07-24 20:01 UTC. Price alerts remain at zero.
2. Visitor, page-view, bounce-rate, comparison, traffic-source, and UTM metrics are unavailable from the current admin API.
3. GTM is present on four sampled live pages, but conversion-event delivery for signup, watchlist add, comparison, and newsletter subscribe is unverified.
4. One signup and one watchlist add landed in the completed ET day. Both exceed their tiny seven-day averages by more than 20%, but the sample is too small to call a trend.
5. Drip stats report 0 sent rows and 20 pending users. Verify scheduler execution and sent-email telemetry.

No public marketing claim should be based on TicketScan price data until the documented tracking outage is resolved.
