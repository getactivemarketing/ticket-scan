# Email Daily — 2026-12-20

Checked against the deployed admin API on 2026-12-20. No email send, drip run, or blast was triggered.

## Drip Campaign

- Emails sent (24h): **0 recorded**
- By email #: **E1: 0, E2: 0, E3: 0, E4: 0, E5: 0**
- Failures/bounces: **Not exposed by the admin API**; no send was attempted during this check.
- All-time drip rows: **0** (`/api/admin/drip-stats` returned `stats: []`).
- Pending-user response: **20 users returned**, capped by the endpoint. Every returned user has `last_email_sent: 0`; this is not a full pending-user count.
- Operational concern: the existing drip brief contains unsupported alert and price-data promises. Do not send those templates while the product-status restriction is active.

## Price Alerts

- Alerts triggered (24h): **0**
- All-time alert rows: **0** (`/api/admin/alerts` returned `total: 0`).
- Events with drops: **None available**.
- Delivery failures: **Not exposed by the admin API**.
- Internal status: price tracking and alert delivery remain unavailable. This is an internal diagnostic only and must not appear as a product promise in email copy.

## Subscriber Growth

- New subscribers (last 24h): **0**
- Unsubscribes (last 24h): **0 observed**; the endpoint exposes current subscriber state, not an unsubscribe event log.
- Net: **0 observed**
- Total active: **8**
- Total records: **8**
- Active source breakdown: **site-footer 4, homepage 1, onsales 1, test 1, api-test 1**

## Platform Context

- Total users: **284**
- Users today: **0**
- Users this week: **2**
- Saved watchlist items: **264**
- Distinct users with saved items: **161**
- Active alerts: **0**
- Favorites: **36**

These are administrative metrics. “Saved watchlist items” does not mean events with working price tracking.

## Watchlist Digest Prep

The full watchlist endpoint returned **264 saved items**. One saved event falls within the next 14 days: **Phish — 2027-01-01 — Madison Square Garden, New York**. A status-safe recipient block is in [watchlist-digest-2026-12-20.md](watchlist-digest-2026-12-20.md).

The digest uses saved-event metadata, venue guidance, and outbound shopping hygiene only. It contains no price, alert, trend, price-history, or buy/wait recommendation claims.

## Subject-Line and CTA Tests

Recommended test for today’s safe saved-event digest:

- **A:** Your TicketScan saved-event check-in
- **B:** One event on your TicketScan list is coming up
- **Preview:** Your saved event, venue details, and a few ticket-buying checks worth keeping handy.

CTA:

- Primary: **View your saved events** → `https://www.ticketscan.io/watchlist`
- Keep it above the fold and use one primary CTA.

Do not ship the existing alert-oriented drip subjects until their copy is rewritten.

## Escalation

1. **Engineering:** drip stats remain empty and the admin API exposes no bounce/failure telemetry. Add durable send-attempt/result logging and provider delivery-status visibility.
2. **Lifecycle/Content:** rewrite the current drip templates before the next scheduled run; remove alert, price-history, price-trend, buy/wait, and TicketScan savings claims.
3. **Analytics Agent:** subscriber net growth is **0 observed** today; active base is **8**, with **4** from `site-footer`, **1** `homepage`, **1** `onsales`, and **2** test sources.
