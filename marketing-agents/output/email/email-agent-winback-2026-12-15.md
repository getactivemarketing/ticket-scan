## Email Agent Handoff — Win-back Content — 2026-12-15

No emails were sent or queued today. The API cannot identify inactive users by last visit, and there is no safe lifecycle-email queue with idempotency and suppression checks.

Use [churn-interventions-2026-12-15.md](../growth/churn-interventions-2026-12-15.md) for the three draft tiers after the audience is verified.

Required before launch:

- `last_seen_at` or equivalent authenticated activity timestamp;
- per-user current watchlist and event-page state;
- delivery, open, click, bounce, complaint, and unsubscribe events;
- consent and suppression checks;
- an idempotent admin queue endpoint and send audit.

Supported message value: saved events, onsale/presale timing, venue guidance, and outbound purchase links. Do not mention price tracking, price history, price changes, alerts, buy/wait recommendations, or TicketScan savings statistics.
