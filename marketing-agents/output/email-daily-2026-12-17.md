# Email Daily — 2026-12-17

Checked against the deployed admin API on 2026-12-17. No email send or blast was triggered.

## Drip Campaign

- Emails sent (24h): **0**
- By email #: **E1: 0, E2: 0, E3: 0, E4: 0, E5: 0**
- Failures/bounces: **Not exposed by the admin API**; no send was attempted during this check.
- All-time drip rows: **0** (`/api/admin/drip-stats` returned `stats: []`), so the campaign has no recorded successful sends.
- Pending-user response: **20 users returned**, capped by the endpoint at 20. Every returned user has `last_email_sent: 0`; this is not a full pending-user count.
- Operational concern: the live templates for E1–E3 still reference price alerts, price movement, or unsupported TicketScan price data. Do not send those templates while the product-status restriction is active.

## Price Alerts

- Alerts triggered (24h): **0**
- All-time alert rows: **0** (`/api/admin/alerts` returned HTTP 200 with `total: 0`).
- Delivery failures: **Not exposed by the admin API**.
- Internal status: price tracking and alert delivery remain unavailable. This is an internal diagnostic only and must not appear as a product promise in email copy.

## Subscriber Growth

- New subscribers (last 24h): **0**
- Unsubscribes (last 24h): **0**
- Net: **0**
- Total active: **8**
- Total records: **8**
- Active source breakdown: **site-footer 4, homepage 1, onsales 1, test 1, api-test 1**

## Platform Context

- Total users: **282**
- Users today: **0**
- Users this week: **0**
- Saved watchlist items: **262**
- Watchlist items with a target price: **0**
- Favorites: **36**

These counts are administrative metrics. “Saved watchlist items” does not mean events with working price tracking.

## Watchlist Digest Prep

The full watchlist endpoint returned all **262** saved items. There are **no saved events dated from 2026-12-17 through 2026-12-31**, so there are no personalized 14-day urgency blocks to send today.

The send-ready, status-safe template is in [watchlist-digest-2026-12-17.md](watchlist-digest-2026-12-17.md). It uses saved-event metadata, venue guidance, and outbound shopping hygiene only; it contains no price, alert, trend, or buy/wait recommendation claims.

## Subject-Line and CTA Tests

Recommended test for a safe saved-event digest:

- **A:** Your TicketScan saved-event check-in
- **B:** A quick look at the events you saved
- **Preview:** Your saved events, upcoming dates, and a few ticket-buying checks worth keeping handy.

CTA:

- Primary: **View your saved events** → `https://www.ticketscan.io/watchlist`
- Keep above the fold and use one primary CTA.

For a future replacement E1 onboarding email, test:

- **A:** You saved an event. Here’s what TicketScan can help with
- **B:** Your ticket search, minus the scavenger hunt
- **Preview:** Find the event, check the venue details, and compare the all-in total before checkout.

Do not A/B test or ship the current E1–E3 production subjects until their prohibited claims are rewritten.

## Escalation

1. **Engineering:** drip stats remain empty and the admin API exposes no bounce/failure telemetry. Add a durable send-attempt/result log and provider delivery-status visibility.
2. **Lifecycle/Content:** rewrite E1–E3 before the next scheduled run; remove alert, price-history, price-trend, buy/wait, and TicketScan savings claims.
3. **Analytics Agent:** subscriber net growth is **0** today; active base is **8**, with **4** from `site-footer`, **1** `homepage`, **1** `onsales`, and **2** test sources.

