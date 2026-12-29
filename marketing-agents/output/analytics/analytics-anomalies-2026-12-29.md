# Analytics Anomaly Alerts — 2026-12-29

## High priority

- No visitor, pageview, bounce, traffic-source, or conversion reporting is available. GTM loads, but no application events are emitted.
- Price history is frozen: 202 records exist, newest `checked_at` is 2026-07-24 20:01 UTC. Price tracking remains down; no public price or alert claims are permitted.
- Drip stats show 20 pending users and 0 sent records; all sampled pending users have `last_email_sent: 0`. Do not trigger a backlog send without review.

## Medium priority

- The popular-events endpoint returns historical event dates and equal watch counts rather than a current-period trend. It is not suitable for daily demand reporting.
- The newest exposed activity record is 2026-12-21. Because anonymous and frontend actions are not logged, this does not establish a site outage.

## Resolved/not reproduced

- `/api/admin/alerts?limit=10000` returned HTTP 200 with an empty list today; the handoff’s previously reported HTTP 500 was not reproduced.
