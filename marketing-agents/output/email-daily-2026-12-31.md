# Email Daily — 2026-12-31

## Drip Campaign

- Emails sent (24h): **0 recorded**. `/api/admin/drip-stats` returned no rows at all, so there are no sends recorded for E1–E5 in the campaign table.
- By email #: E1: 0 recorded, E2: 0 recorded, E3: 0 recorded, E4: 0 recorded, E5: 0 recorded.
- Failures/bounces: **Not measurable from the admin endpoint.** It exposes send counts only and has no bounce/failure table or delivery-provider event feed.
- Pending users returned by the endpoint: 20 (the endpoint caps this list at 20); every listed user has `last_email_sent: 0`.

**Escalation:** Drip delivery needs an operational check before any campaign is described as running. Verify the Railway process has SMTP credentials, inspect Nodemailer/Gmail logs, and confirm `drip_emails_sent` receives a row after a controlled test. Do not manually trigger a blast from this report.

## Price Alerts

- Alerts triggered (24h): **0 recorded**. `/api/admin/alerts` returned `total: 0`.
- Events with drops: **None available.** Price tracking is down and no price data has been recorded since 2026-07-24.
- Delivery failures: **Not measurable from the admin endpoint.** No alert-delivery failure telemetry is exposed.

This is an internal status note. Public email copy must not promise price tracking, price history, price-drop alerts, target-price alerts, or buy/wait/hold recommendations.

## Subscriber Growth

- New subscribers today: **0** (the latest subscriber is dated 2026-11-10).
- Sources for new subscribers today: **None**.
- Unsubscribes today: **0 recorded**; the endpoint returned no rows with `unsubscribed_at` populated.
- Net: **0**.
- Total active: **8**.
- Total records, including inactive: **8**.

## Watchlist Digest Prep

- Total watchlist rows: 265.
- Future-dated rows on or after 2026-12-31: 7.
- Users with future-dated rows: 6.
- Events within 14 days: 2 (Phish at Madison Square Garden on 2026-12-31 and 2027-01-01).
- Digest content: see `watchlist-digest-2026-12-31.md`.

The digest uses event date, venue, and city only. It omits price movement and recommendations because those data are unavailable.

## Subject Line / CTA Test

- Version A: **Your TicketScan watchlist: 7 events on deck**
- Version B: **Two Madison Square Garden dates are almost here**
- Preview: **Your saved events, dates, and venues in one quick update.**
- Primary CTA: **Open your watchlist** → https://www.ticketscan.io/watchlist
- Test status: draft only; no send was triggered.

## Analytics Handoff

Agent 7: subscriber total is 8 active; net subscriber growth today is 0. There are 265 watchlist rows overall, with 7 future-dated rows belonging to 6 users. Treat watchlist rows as saved events, not active price tracking.
