## TicketScan Anomaly Alerts — 2026-12-23

### Critical

- Conversion events are not instrumented. GTM loads, but no `dataLayer.push` calls were found for signup, watchlist add, comparison, or newsletter subscription.

### High

- `/signup` returns HTTP 404; `/register` is the working registration route.
- Price history has no records newer than 2026-07-24. Current price tracking and alert metrics must remain suppressed.
- Drip stats show 0 sent emails and 20 pending users in the returned sample.

### Medium

- Popular-events data is all-time and date-specific, not a 24-hour trend feed.
- Visitor, pageview, source/medium, UTM, and bounce-rate metrics are unavailable from the connected admin API.

### Operational note

`/api/admin/alerts` returned HTTP 200 with an empty result on this run; no triggered alerts are recorded.
