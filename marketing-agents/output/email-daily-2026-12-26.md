# Email Daily — 2026-12-26

Checked against the deployed admin API on 2026-12-26. No email send, drip run, or blast was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: E1: **0**, E2: **0**, E3: **0**, E4: **0**, E5: **0** recorded
- Failures/bounces: **Not exposed by the admin API**
- Open and click rates: **Not available**; the current stats endpoint records sends only
- Current campaign stats: **no rows returned**
- Pending users returned by the API: **20** (endpoint-capped; not a full pending-user count)
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

Keep the existing drip paused until its price-alert and price-based savings copy is rewritten. Those claims are currently unsupported.

## Price Alerts

- Alerts triggered (24h): **0 recorded**
- Events with drops: **None available**
- Delivery failures: **Not exposed by the admin API**
- Total triggered alerts in the system: **0**
- Active target-price items: **0**

Price tracking remains unavailable per `marketing-agents/PRODUCT-STATUS.md`. This is an internal diagnostic only; no price movement, price history, trend, or buy/wait language belongs in customer email.

## Subscriber Growth

- New subscribers in the last 24 hours: **0**
- New-subscriber source breakdown: **none**
- Unsubscribes in the last 24 hours: **0 observed**; the endpoint exposes current state, not an unsubscribe event log
- Net observed: **0**
- Total active: **8**
- Total records: **8**
- Active source breakdown: site-footer **4**, homepage **1**, onsales **1**, test **1**, api-test **1**

## Watchlist Digest Prep

- Saved watchlist items: **265**
- Distinct users with saved items: **161**
- Items with target prices: **0**
- Events in the next 14 days, inclusive of **2026-12-26 through 2027-01-09**: **2**
- Users with an upcoming saved event: **1**
- Upcoming events: **Phish — 2026-12-31 and 2027-01-01 — Madison Square Garden, New York**

The status-safe, send-ready fallback is in [watchlist-digest-2026-12-26.md](watchlist-digest-2026-12-26.md). It uses verified saved-event metadata and general checkout hygiene only.

## Subject Line / CTA Test

- Version A: `Your TicketScan watchlist: 2 events coming up`
- Version B: `Two dates on your radar—quick TicketScan check-in`
- Preview: `Your saved event dates, venue details, and a few checkout checks worth keeping handy.`
- Primary CTA: `View my watchlist` → `https://www.ticketscan.io/watchlist`
- Placement: above the fold; repeat once after the event block if the template supports it

No live A/B test was run because the API exposes no send, open, or click instrumentation and today’s drip run was held.

## Platform Context

- Total users: **284**
- Users today: **0**
- Users this week: **0**
- Saved watchlist items: **265**
- Active alerts: **0**
- Favorites: **36**

“Saved watchlist items” does not mean events with working price tracking.

## Escalation

1. **Lifecycle/Content:** rewrite all five drip templates to remove price-alert, price-history, price-trend, buy/wait, and TicketScan savings claims.
2. **Engineering:** add durable send-attempt/result logging plus provider delivery, bounce, open, and click telemetry.
3. **Analytics Agent:** record **0** new subscribers, **0** net growth, **8** active subscribers, **0** recorded drip sends, **0** triggered alerts, **265** saved watchlist items, and **161** users with saved items.
