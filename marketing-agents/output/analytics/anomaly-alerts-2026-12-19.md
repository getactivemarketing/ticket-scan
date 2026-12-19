# Anomaly Alerts — 2026-12-19

## HIGH — conversion measurement is not operational

GTM loads, but the frontend does not push signup, watchlist-add, comparison, newsletter, outbound-click, or UTM events. Visitor, traffic-source, funnel, and page-level performance metrics therefore cannot be reported reliably.

## HIGH — price-history pipeline remains stale

The production price-history endpoint returned 50 capped rows, with the newest record dated 2026-07-24. Triggered price alerts are zero. This is consistent with the known source/API outage and must remain excluded from public product claims.

## MEDIUM — drip campaign has no recorded sends

The drip schedule exists, but `/api/admin/drip-stats` returned an empty sent-stat array. Confirm scheduler execution, SMTP delivery, and insert/unique-constraint handling before counting campaign performance.

## LOW — growth volume is too small for inference

There was one signup and one watchlist add in the last 24 hours, with two of each over seven days. The positive direction is real; the sample is not large enough to call it a trend.
