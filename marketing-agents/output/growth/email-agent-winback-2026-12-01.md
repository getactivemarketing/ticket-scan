# Email Agent Handoff — 2026-12-01

## Queue status

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- Verified inactive-user recipients: **0 determinable**
- Unsubscribe suppression: all 8 currently returned newsletter records are active; historical unsubscribe events are not available.

## Why this is a handoff, not a send

The admin API exposes registration and watchlist counts, but not last visit, email opens/clicks, or a lifecycle-email queue. Sending to guessed churn segments would risk both poor targeting and unsupported product claims. Use the drafts in [churn-interventions-2026-12-01.md](churn-interventions-2026-12-01.md) once those controls exist.

## Safe content boundary

Email may mention saved events, onsale/presale timing, venue guides, and links to Ticketmaster or TicketNetwork. It must not mention price tracking, price history, price trends, price-drop alerts, target-price alerts, or buy/wait recommendations.
