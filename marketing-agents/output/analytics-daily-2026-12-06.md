## TicketScan Daily Dashboard — 2026-12-06

Data window: UTC calendar-day counts for 2026-12-06, with 2026-12-05 as yesterday and 2026-11-30–2026-12-06 as the seven-day window. The admin activity feed currently exposes only its latest 20 records; user, watchlist, newsletter, alert, and price-history totals were fetched with the full available pagination.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.14/day | ↓ |
| Watchlist Items Added | 0 | 0 | 0/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0/day reported | → |

N/A means the current admin API does not expose a reliable metric for that field. “Watchlist items” are saved rows, not price tracking; price tracking is currently down.

### Totals

- Total registered users: **279**
- Total active watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total price history records: **202**; latest record: **2026-07-24 20:01 UTC**
- Triggered price alerts: **0**
- Drip emails: **0 recorded in `/api/admin/drip-stats`**; **20 users pending** according to the same endpoint

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No traffic-source or UTM report is available from the admin API, and UTM persistence could not be confirmed in the app source.

### Top Pages (24h)

Unavailable: no page-view or bounce-rate data is exposed by the current admin API.

### Popular Events Being Tracked

These are the top five rows returned by `/api/admin/popular-events`; the endpoint reports saved watchlist rows, not active price tracking:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saved rows
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 saved rows
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows

### Competitor Activity

- **StubHub:** A StubHub newsroom post documented a Paze promotion offering $20 off qualifying $150+ purchases in October 2026; its stated campaign period ended November 15, so it is not treated as an active December offer. [StubHub newsroom](https://newsroom.stubhub.com/2026/10/19/stubhub-paze-promotion-20-off/)
- **Vivid Seats:** The notable current development is financial rather than product-led: Vivid announced a recapitalization support agreement in November 2026. [Vivid Seats investor release](https://investors.vividseats.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive)
- **SeatGeek:** No clearly material new product launch or active promotion was confirmed in this check. SeatGeek’s public offers page remains available. [SeatGeek offers](https://seatgeek.com/seatgeek-tickets/offers)
- **Category signal:** ChatGPT’s live-events search is rolling out in the U.S., increasing the importance of structured event discovery and clear outbound purchase paths. [TechRadar report](https://www.techradar.com/ai-platforms-assistants/i-tried-chatgpts-new-live-events-search-to-find-a-show-in-new-york-city-and-it-might-change-how-i-buy-tickets)

### 🚨 Anomalies & Alerts

- **Critical data gap:** Price history has no records after July 24, consistent with the documented tracking outage. Do not publish price-history, price-drop-alert, buy/wait/hold, or TicketScan price-statistic claims.
- **Tracking gap:** Visitor, page-view, bounce, comparison, traffic-source, and UTM metrics are unavailable from the current admin API.
- **Conversion instrumentation:** GTM is present on sampled live pages, but the four requested conversion events were not verifiable from static HTML/local source inspection. See the validation log.
- **Activity freshness:** The latest admin activity is a signup on December 3; there are no recorded December 5–6 signup, watchlist, or newsletter events.
- **Drip anomaly:** `/api/admin/drip-stats` reports an empty sent-statistics array while listing 20 pending users. Treat “0 sent” as reported telemetry, not proof that every scheduled email attempt failed.

### Source Snapshot

- Admin API checked: `stats`, `users`, `watchlist`, `newsletter`, `alerts`, `activity`, `popular-events`, `drip-stats`, `price-history`
- All endpoints returned HTTP 200 with the admin header.
- Current platform totals from `/api/admin/stats`: 279 users, 261 watchlist items, 8 active subscribers, 0 active/triggered alerts.
