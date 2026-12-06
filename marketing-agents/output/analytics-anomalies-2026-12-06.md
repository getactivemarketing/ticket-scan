## TicketScan Analytics Anomalies — 2026-12-06

1. Price-history ingestion remains stale: 202 records exist, with the latest checked at 2026-07-24 20:01 UTC.
2. Visitor, page-view, bounce-rate, comparison, traffic-source, and UTM metrics are not available from the current admin API.
3. GTM is present on sampled live pages, but conversion-event delivery for signup, watchlist add, comparison, and newsletter subscribe is unverified.
4. The activity feed has no December 5–6 signup, watchlist, or newsletter records; its latest record is a December 3 signup.
5. Drip stats report 0 sent rows and 20 pending users. This needs operational verification because an empty stats array does not distinguish “not sent” from missing telemetry.

No public marketing claim should be based on TicketScan price data until the documented tracking outage is resolved.
