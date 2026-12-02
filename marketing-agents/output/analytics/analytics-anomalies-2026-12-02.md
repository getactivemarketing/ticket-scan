## TicketScan Analytics Anomalies — 2026-12-02

1. **Critical telemetry gap:** visitor, pageview, bounce-rate, source, comparison, and conversion metrics are not available from the current integration.
2. **Conversion instrumentation missing:** GTM loads on sampled routes, but no explicit signup, watchlist-add, comparison, or newsletter events are present in source.
3. **Price tracking remains down:** 202 historical records, newest 2026-07-24; 0 alerts returned. Do not use price-history data in public copy.
4. **Drip campaign observability gap:** stats array is empty; 20 users are pending, so send volume cannot be confirmed.
5. **Activity is dormant:** no signup, watchlist, or newsletter activity in the last 24 hours; latest signup was 2026-11-26.

Recommended priority: instrument conversion events and UTM persistence first, then add an admin analytics export so daily channel and funnel reporting is measurable.
