## Email Daily — 2026-12-27

Run window: 2026-12-26 11:20 UTC through 2026-12-27 11:20 UTC. Sources checked: deployed admin API (`drip-stats`, `alerts`, `newsletter`, `stats`, and `watchlist`).

### Drip Campaign

- Emails sent (24h): 0 recorded; the cumulative `stats` array is empty.
- By email #: E1: 0 recorded, E2: 0 recorded, E3: 0 recorded, E4: 0 recorded, E5: 0 recorded.
- Failures/bounces: Unknown — the endpoint exposes no delivery-failure or bounce telemetry.
- Pending users: 20 returned by the endpoint; all have `last_email_sent: 0`, including users older than the scheduled Day 3/7/14/21/30 windows.
- Status: Escalate to engineering. The drip pipeline appears stalled. Do not trigger a blind production send until SMTP/Railway logs are checked and the templates are revised to remove price-alert claims.

### Price Alerts

- Alerts triggered (24h): 0 returned; total recorded alerts is also 0.
- Events with drops: None reported. Price tracking is currently down, so no price movement or recommendation copy is available.
- Delivery failures: Unknown — the alerts endpoint exposes sent alerts, not failed deliveries.
- Status: Do not send a price-alert digest or imply that TicketScan is tracking prices, price history, targets, or buy/wait calls.

### Subscriber Growth

- New subscribers: 0 in the last 24 hours.
- Source breakdown: None today. Existing active list sources: site-footer 5, onsales 1, homepage 1, test 1.
- Unsubscribes: 0 recorded; no active subscriber has an `unsubscribed_at` timestamp.
- Net: +0.
- Total active: 8. Total rows: 8.

### Product / Data Notes

- Admin stats: 284 users, 265 watchlist items, 8 active subscribers, 0 triggered alerts.
- Watchlist records are not price tracking. They can support event and onsale reminders only.
- One watchlist segment has two upcoming events within 14 days: Phish at Madison Square Garden on 2026-12-31 and 2027-01-01. No current-price or recommendation fields are available.

### Subject Line A/B Variants

No campaign was sent today, so no live A/B test ran. Safe variants for a future event/onsale digest:

- A: `Your TicketScan watchlist: 2 dates coming up`
- B: `Two events on your watchlist are almost here`

Recommended CTA: `View event details` or `Check onsale information`.
Avoid: price alerts, price movement, target prices, buy-now language, and any claim based on TicketScan price data.

### Escalation

P0/P1 operational issue: the drip campaign has no recorded sends while 20 users are pending. Engineering should inspect the Railway application logs and Gmail SMTP configuration before any manual run. The existing drip subject/content that promotes price alerts must also be held until product status changes.

