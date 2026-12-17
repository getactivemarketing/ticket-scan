# Email Agent Handoff — Win-back — 2026-12-17

## Status

No emails were queued or sent. The live admin API exposes no targeted lifecycle-email queue, no last-seen field, and no delivery/open/click audit. `/api/admin/drip-stats` reports 0 sent rows and 20 pending users. Do not trigger the existing drip: its copy references unavailable price-alert functionality.

## Safe content

Use the three drafts in [churn-interventions-2026-12-17.md](../growth/churn-interventions-2026-12-17.md). They use only saved-event details, venue guides, onsale timing, and buying links.

## Required before send

1. Add a verified inactivity field or event stream.
2. Add consent, unsubscribe, bounce, complaint, and frequency-cap suppression.
3. Add idempotent queue records and delivery/open/click attribution.
4. Repair or replace the existing drip copy, removing claims about price tracking, price history, alerts, and buy/wait recommendations.

## Suggested first cohort

After instrumentation, start with a small, consented Tier 1 cohort of users with a saved event and 7–10 days of confirmed inactivity. Hold out a control group and measure return-to-watchlist and outbound ticket-link clicks; do not promise savings or price changes.
