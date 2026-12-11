## TicketScan Daily Dashboard — 2026-12-11

Data window: completed ET calendar day 2026-12-10 (05:00 UTC Dec 10 through 05:00 UTC Dec 11), with 2026-12-09 as yesterday and 2026-12-04 through 2026-12-10 as the seven-day window. The admin API does not expose visitor, page-view, bounce-rate, comparison, traffic-source, or UTM data, so those fields are marked N/A.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 0 | 0.43/day | ↑* |
| Watchlist Items Added | 1 | 0 | 0.14/day | ↑* |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0/day reported | → |

\* The percentage changes are mathematically large because the seven-day baseline is very small; treat these as low-volume signals, not meaningful growth evidence.

### Totals

- Total registered users: **282**
- Total active watchlist items: **262**. These are saved rows, not events with active price tracking.
- Total active newsletter subscribers: **8**
- Total price history records: **202**; newest record: **2026-07-24 20:01 UTC**
- Triggered price alerts: **0**
- Drip email stats: **0 sent rows reported**; **20 pending users** reported by `/api/admin/drip-stats`

Price tracking remains down. Do not use the price-history count or any historical price record for public performance or buying claims.

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No attribution report or UTM persistence is exposed by the current admin API.

### Top Pages (24h)

Unavailable: the current analytics/admin surfaces do not expose page views or bounce rates.

### Popular Events Being Tracked

The popular-events endpoint reports saved watchlist rows, not active price tracking. Its top five returned rows were:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saved rows
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 saved rows
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows

The endpoint returns separate event IDs for the repeated Harry Styles rows; no additional deduplication was applied in this report.

### Competitor Activity

- **StubHub:** Its newsroom lists a December 3, 2026 announcement naming StubHub the official secondary ticket marketplace partner of the Hondo Rodeo Fest. This is a partnership/brand-distribution signal, not a confirmed consumer pricing change. [StubHub newsroom](https://newsroom.stubhub.com/)
- **SeatGeek:** Its official offers page currently says no offers are available, but the search result is stale enough that this should not be treated as a definitive live promotion check. [SeatGeek offers](https://seatgeek.com/seatgeek-tickets/offers)
- **Vivid Seats:** A third-party ad-monitoring result reports an active Harry Styles ad using `VIVID20`; this is not an official Vivid Seats source, so it is a watch item rather than a verified promotion. [Ad observation](https://www.sprites.ai/vivid-seats-ads/ad/1112750414509412)

### 🚨 Anomalies & Alerts

- **Critical data gap:** Price history remains frozen at 202 records; newest record is July 24, 2026. Price alerts remain at zero. Keep all price-tracking claims out of public copy.
- **Tracking gap:** Visitor, page-view, bounce-rate, comparison, traffic-source, and UTM metrics remain unavailable.
- **Conversion instrumentation:** GTM loads on four sampled deployed pages, but signup, watchlist-add, price-comparison, and newsletter conversion delivery could not be verified. See the validation log.
- **Low-volume spike:** One signup and one watchlist add occurred in the completed ET day versus seven-day averages of 0.43 and 0.14 per day. This is a >20% mathematical move from a near-zero baseline, not a reliable trend.
- **Drip telemetry:** The endpoint reports no sent-stat rows and 20 pending users. This needs operational verification; the response does not distinguish failed delivery from missing sent telemetry.

### Source Snapshot

- Admin API checked with the admin header: `stats`, `users`, `watchlist`, `newsletter`, `alerts`, `activity`, `popular-events`, `drip-stats`, and `price-history`; all returned HTTP 200.
- Full-window pagination used for users, watchlist, newsletter, alerts, and price-history.
- Live HTML spot-checks: homepage, dashboard, venue page, and newsletter page.
- The requested `analytics-tracking` skill was not installed in this workspace; equivalent checks were performed directly and documented in the validation log.
