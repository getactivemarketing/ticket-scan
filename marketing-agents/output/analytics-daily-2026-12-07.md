## TicketScan Daily Dashboard — 2026-12-07

Data window: UTC calendar-day counts for 2026-12-07, with 2026-12-06 as yesterday and 2026-12-01–2026-12-07 as the seven-day window. The current date is still partial. User, watchlist, newsletter, and alert counts were fetched with pagination. The activity endpoint exposes only its latest 20 records.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 1 | 0.29/day | ↓ |
| Watchlist Items Added | 0 | 0 | 0/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0/day reported | → |

N/A means the current admin API does not expose a reliable metric for that field. “Watchlist items” are saved rows, not active price tracking; price tracking remains down.

### Totals

- Total registered users: **280**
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

No traffic-source, page-view, or UTM report is available from the current admin API, so conversion rates are not calculable.

### Top Pages (24h)

Unavailable: no page-view or bounce-rate data is exposed by the current admin API.

### Popular Events Being Tracked

The endpoint reports saved watchlist rows, not active price tracking. The top five returned rows were tied at two saved rows each:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saved rows
2. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saved rows
3. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 saved rows
4. World Cup: Match 68 Group L - Croatia vs Ghana — Lincoln Financial Field, Philadelphia — 2 saved rows
5. Noah Kahan: The Great Divide Tour — Kia Center, Orlando — 2 saved rows

### Competitor Activity

- No clearly verified, material new product launch or pricing change from SeatGeek, StubHub, or Vivid Seats was confirmed in the quick check.
- Recent search results did surface third-party Vivid Seats promotional coverage, including a reported 10% offer and a $30 code in editorial ticket guides. Treat these as marketing signals, not confirmed official campaign details. [Wired Vivid Seats promo coverage](https://www.wired.com/story/vivid-seats-promo-code/), [Billboard residency guide](https://www.billboard.com/culture/product-recommendations/current-las-vegas-residencies-shows-9654876/)
- The broader signal is continued editorial demand around major tours and residencies, which supports keeping event discovery and onsale-date content prominent.

### 🚨 Anomalies & Alerts

- **Critical data gap:** Price history remains at 202 records, with no record after July 24. Do not publish price-history, price-drop-alert, buy/wait/hold, or TicketScan price-statistic claims.
- **Tracking gap:** Visitor, page-view, bounce, comparison, traffic-source, and UTM metrics remain unavailable.
- **Conversion instrumentation:** GTM is present on sampled live pages, but signup, watchlist-add, comparison, and newsletter conversion events were not verifiable. See the validation log.
- **Low activity:** The only signup in the last 24 hours was on December 6; the latest 20-record activity feed contains no December 7 actions.
- **Drip anomaly:** `/api/admin/drip-stats` reports an empty sent-statistics array while listing 20 pending users. Treat “0 sent” as reported telemetry, not proof that every scheduled delivery attempt failed.

### Source Snapshot

- Admin API checked: `stats`, `users`, `watchlist`, `newsletter`, `alerts`, `activity`, `popular-events`, `drip-stats`, `price-history`
- All requested endpoints returned usable HTTP 200 responses with the admin header.
- Current platform totals from `/api/admin/stats`: 280 users, 261 watchlist items, 8 active subscribers, 0 active/triggered alerts.
