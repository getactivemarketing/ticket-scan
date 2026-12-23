# Email Daily — 2026-12-23

Checked against the deployed admin API on 2026-12-23. No email send, drip run, or blast was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: **E1: 0, E2: 0, E3: 0, E4: 0, E5: 0**
- Failures/bounces: **Not exposed by the current API**
- Current campaign stats: **no rows returned**
- Pending users returned by the API: **20** (endpoint-capped; not a full pending-user count)
- Schedule: E1 day 3, E2 day 7, E3 day 14, E4 day 21, E5 day 30

The existing drip brief contains unsupported price-alert and price-data claims. Keep it paused until all five templates are rewritten.

## Price Alerts

- Alerts triggered (24h): **0**
- Events with drops: **None**
- Delivery failures: **Not exposed by the current API**
- Total triggered alerts in the system: **0**
- Active target-price items: **0**

Price tracking remains unavailable per `marketing-agents/PRODUCT-STATUS.md`. This is an internal diagnostic only and must not become a product promise in email copy.

## Subscriber Growth

- New subscribers in the last 24 hours: **0** (no new records observed)
- Unsubscribes in the last 24 hours: **0 observed**; the endpoint exposes current state, not an unsubscribe event log
- Net observed: **0**
- Total active: **8**
- Total records: **8**
- Active source breakdown: **site-footer 4, onsales 1, homepage 1, test 1, api-test 1**

## Watchlist Digest Prep

- Saved watchlist items: **265**
- Distinct users with saved items: **161**
- Events in the next 14 days, inclusive of **2026-12-23 through 2027-01-06**: **2**
- Users with an upcoming saved event: **1**
- Upcoming events: **Phish — 2026-12-31 and 2027-01-01 — Madison Square Garden, New York**

The status-safe, send-ready fallback is in [watchlist-digest-2026-12-23.md](watchlist-digest-2026-12-23.md). It uses saved-event dates, venue information, and general checkout hygiene only. It contains no price, alert, trend, history, or buy/wait recommendation claims.

## Subject-Line / CTA Test

- Version A: `Your TicketScan saved-event check-in`
- Version B: `Two dates you saved are coming up`
- Preview: `Your saved event dates, venue details, and a few checkout checks worth keeping handy.`
- Primary CTA: `View my saved events` → `https://www.ticketscan.io/watchlist`
- Placement: above the fold; repeat once after the event block if the template supports it

Do not use the current price-alert-oriented drip subjects until their copy is rewritten.

## Analytics Handoff

Agent 7 should record: **0** new subscribers, **0** net growth, **8** active subscribers, **0** recorded drip sends, **0** triggered price alerts, **265** saved watchlist items, and **161** users with saved items. Open, click, bounce, and SMTP-failure metrics are unavailable from the current admin API.

## Escalation

1. **Engineering:** add durable send-attempt/result logging and provider delivery-status visibility; the current API cannot report failures or bounces.
2. **Lifecycle/Content:** rewrite all five drip templates to remove alert, price-history, price-trend, buy/wait, and TicketScan savings claims.
