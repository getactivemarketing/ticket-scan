# TicketScan Anomaly Alerts — 2026-12-28

## High priority

- Visitor, pageview, bounce-rate, traffic-source, UTM, and comparison-run metrics are unavailable from the current analytics/API surface.
- Price tracking remains stale: newest returned price-history record is 2026-07-24; no current price or alert claims are supportable.
- Drip delivery is unverified: zero sent-stat rows with 20 pending users.

## Medium priority

- Conversion events are not implemented in frontend source despite GTM loading on the tested routes.
- Activity endpoint exposes only 20 rows and no pagination metadata, limiting behavior and retention analysis.

## Recommended owners/actions

- **Engineering:** add typed conversion-event instrumentation and a read-only analytics export.
- **Lifecycle/email:** inspect cron execution, SMTP credentials, and drip idempotency before triggering a campaign.
- **Product/data:** restore price-source integrations before using price or alert metrics in reporting or public copy.
