# TicketScan Daily Dashboard — 2026-12-19

Data pulled from the production admin API on 2026-12-19. Counts for users, watchlist items, and newsletter subscribers were fetched with the endpoint's pagination raised to 1,000. “Today” means the preceding 24 hours; “7-Day Avg” is the trailing seven-day total divided by seven.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 1 | 0.29 | ↑ |
| Watchlist Items Added | 1 | 1 | 0.29 | ↑ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 | 0 | 0.00 | → |
| Drip Emails Sent | 0* | 0* | N/A | — |

`N/A` means the product does not currently record that event in the admin data. The arrows compare today with the trailing seven-day daily average; the small absolute base makes the signup and watchlist “increase” directional only, not statistically meaningful. `*` Drip stats returned no sent rows; the endpoint does not expose a daily send history.

## Totals

- Total registered users: **284**
- Total active watchlist items: **264**
- Total newsletter subscribers (active): **8**
- Available price-history rows: **50 returned by the capped endpoint**; newest row is dated 2026-07-24

## Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

GTM is present, but no UTM persistence or conversion-event data is available to segment traffic.

## Top Pages (24h)

Not available. No pageview or bounce-rate dataset is exposed through the current admin API, and the frontend has no connected analytics reporting feed.

## Popular Events Being Saved

The production `/api/admin/popular-events` endpoint returned five events tied at two watchlist items each:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-09-04
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-08-28
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2026-07-13
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2026-06-16
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-08-29

These are watchlist saves, not price tracking.

## Competitor Activity

- **SeatGeek:** published a 2026 product-releases recap describing AI-powered natural-language discovery and seat-level pricing models. This is a meaningful positioning signal around conversational search and inventory intelligence. [SeatGeek product recap](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** announced a three-year NPU Live partnership on Dec. 16, adding NPU Live events to its marketplace. It also published a Dec. 16 user-agreement update; monitor customer-protection and dispute-policy reaction. [NPU Live partnership](https://newsroom.stubhub.com/2026/12/16/npu-live-adds-stubhub-as-a-ticket-marketplace-via-new-three-year-partnership/), [user-agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/)
- **Vivid Seats:** no comparable official product launch or material promotion was verified in this quick check.

## Anomalies & Alerts

- **High — conversion tracking incomplete:** GTM loads on homepage, dashboard, compare, and venue pages, but the codebase contains no `dataLayer.push` calls for signup, watchlist add, comparison, newsletter subscription, outbound click, or UTM capture. See the validation log.
- **High — price data gap persists:** price history remains stale since 2026-07-24; triggered alerts are zero. Do not use these figures in public marketing as evidence of product performance.
- **Medium — drip reporting empty:** `/api/admin/drip-stats` returned no sent rows despite a five-email schedule and pending users. Verify whether the scheduler is sending and whether delivery is being recorded.
- **Low — low-volume growth:** one signup and one watchlist add occurred in the last 24 hours, versus a seven-day average of 0.29 each. Direction is positive, but the sample is too small for a meaningful growth conclusion.

See [anomaly-alerts-2026-12-19.md](./anomaly-alerts-2026-12-19.md) and [tracking-validation-2026-12-19.md](./tracking-validation-2026-12-19.md).
