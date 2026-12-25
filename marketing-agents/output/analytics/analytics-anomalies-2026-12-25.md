## TicketScan Analytics Alerts — 2026-12-25

Severity: **High for measurement integrity; no confirmed site outage**

1. Funnel measurement is incomplete. GTM loads, but conversion events and UTM capture are absent from the codebase. Visitor, source, page, bounce, and conversion metrics cannot be trusted or produced.
2. Price-history ingestion remains stale. The deployed API reports 202 records, all ending 2026-07-24; no current price-history rows or triggered alerts exist.
3. First-party activity was quiet in the current 24-hour window: 0 new users, 0 watchlist additions, 0 newsletter subscriptions, and 0 drip sends. Because visitor data is missing, cause cannot be distinguished from seasonal inactivity or acquisition loss.

No external mutation was performed. No emails, social posts, or ad changes were triggered.
