## Email Daily — 2026-12-10

Checked the production admin API at 2026-12-10 11:17 UTC. The API exposes cumulative drip records and subscriber records, but not opens, clicks, bounces, SMTP delivery failures, or a 24-hour drip-send filter. Price tracking remains disabled per `PRODUCT-STATUS.md`, so no price-based email copy or performance claim is included.

### Drip Campaign

- Emails sent (24h): 0 recorded; `/api/admin/drip-stats` returned no campaign rows
- By email #: E1: 0, E2: 0, E3: 0, E4: 0, E5: 0 recorded
- Failures: Not measurable; no provider-level delivery or failure log is exposed
- Pending users returned: 20; 18 are at least 3 days from signup and appear due for at least the first drip email
- Older pending users: 16 of the returned 20 are at least 21 days from signup, and all returned users have `last_email_sent: 0`
- Action: Drip run not triggered. `POST /api/admin/drip-run` sends real email and was not authorized by this monitoring task.

### Price Alerts

- Alerts triggered (24h): 0 recorded; `/api/admin/alerts` returned 0 rows and `/api/admin/stats` reports 0 triggered alerts platform-wide
- Events with drops: None observable; price tracking is currently down
- Delivery failures: Not measurable; the admin API exposes no alert-delivery log
- Product-status guard: Do not send price-drop, target-price, price-history, trend, or buy/wait/hold claims

### Subscriber Growth

- New subscribers today: 0
- Sources today: none
- Unsubscribes today: 0 observed
- Net: 0
- Total active: 8
- Total records: 8; all 8 are active

### Watchlist Digest Inputs

- Total saved watchlist items: 262
- Saved events dated 2026-12-10 through 2026-12-24: 1
- Users with an event in that window: 1
- Items with target prices: 0
- Price movement or recommendation changes: Not computable and intentionally omitted because price tracking is down
- Send status: Digest copy is ready for review in [watchlist-digest-2026-12-10.md](watchlist-digest-2026-12-10.md). It uses event timing and venue metadata only.

### Subject-Line and CTA A/B Test

Use only if a send is approved and volume supports a split test. Keep sender, body, audience, and CTA constant.

- Version A — personalization: `Your TicketScan watchlist: 1 event is today`
- Version B — consumer advocate: `Your saved event is today — here’s the useful checklist`
- Preview A: `RUSH: Fifty Something is on your watchlist for today at Rogers Place.`
- Preview B: `Before you head to the arena, check the venue, listing details, and all-in total.`
- Primary CTA: `Review My Watchlist` → `https://www.ticketscan.io/watchlist`
- CTA placement: Above the fold, repeated once after the event block

### Delivery Escalation

1. Investigate why the drip campaign has 0 recorded sends while at least 18 of the 20 returned pending users appear overdue; do not trigger a broad send until SMTP configuration and send logging are verified.
2. Add provider-level send, bounce, open, and click telemetry before making deliverability or subject-line decisions.
3. Keep price-alert messaging paused until fresh price data is being recorded again.
4. Analytics handoff: 282 users, 262 saved watchlist items, 8 active newsletter subscribers, 0 recorded drip sends, 0 recorded triggered alerts, and 1 saved event within the next 14 days.
