## TicketScan Analytics Anomalies — 2026-12-12

- **High:** Conversion events are not instrumented in the frontend. GTM is present, but signup, watchlist-add, comparison, and newsletter events cannot be verified.
- **High:** Visitor, pageview, bounce-rate, traffic-source, UTM, and conversion reporting is unavailable; channel performance should not be inferred.
- **High:** Price history remains stale: 202 records, newest record 2026-07-24 20:01 UTC. Zero alerts are recorded. This is an internal product issue and must not become public price-tracking copy.
- **Medium:** Drip stats show zero sends and 20 pending users, including users more than 30 days from signup. Check scheduler and SMTP delivery.
- **Low:** The latest 24-hour activity window has zero signups, watchlist additions, newsletter subscriptions, and alerts. This is not interpretable as zero traffic without visitor telemetry.

### Competitor note

SeatGeek's official promo page advertises `SEATGEEK10` ($10 off qualifying first in-app purchases over $150). StubHub's latest visible December newsroom item is a planning article, with no new broad promotion surfaced. Vivid Seats' December 11 filing is corporate/financial rather than consumer product activity.
