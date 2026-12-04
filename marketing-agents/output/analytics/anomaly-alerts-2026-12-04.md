## TicketScan Anomaly Alerts — 2026-12-04

- **Critical:** price-history data remains frozen; newest record is July 24, 2026. Price tracking and price-derived public claims remain prohibited.
- **High:** zero signups, watchlist additions, or newsletter subscriptions in the rolling seven-day window except one signup; investigate acquisition and tracking coverage.
- **High:** drip stats are empty while pending users include accounts past every scheduled email window; verify cron execution and SMTP delivery.
- **High:** GTM loads but custom conversion events are absent, blocking trustworthy visitor, funnel, source, UTM, and bounce reporting.
- **Resolved/changed:** `/api/admin/alerts` returned HTTP 200 with zero rows today; the handoff's prior HTTP 500 condition was not reproduced.
