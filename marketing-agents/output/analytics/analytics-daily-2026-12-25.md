## TicketScan Daily Dashboard — 2026-12-25

Measurement window: 2026-12-24 06:00 UTC through 2026-12-25 06:00 UTC. Database counts are from the deployed admin API; visitor/page-view fields are unavailable because no GA/GTM reporting feed is connected to this agent.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29 | ↓ |
| Watchlist Items Added | 0 | 0 | 0.43 | ↓ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 | 0 | 0.00 | → |
| Drip Emails Sent | 0 | 0 | 0.00 | → |

The 7-day averages are computed from the available admin records for the seven preceding 24-hour windows. “N/A” means the platform currently exposes no trustworthy metric for that dimension, not zero activity.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price-history records: **202**

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

UTM/source attribution is not available from the deployed admin API, and no UTM capture implementation was found in the frontend source.

### Top Pages (24h)

Not available. No page-view or bounce-rate report is connected to this workflow.

### Popular Events Being Saved to Watchlists

The API returned a tie at two saves per event. Top five returned rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saves
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 saves
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves

These are watchlist saves, not price-tracking activity.

### Competitor Quick Check

- SeatGeek’s year-end product recap highlights its ChatGPT integration, conversational “Ask SeatGeek” search, and connected game-day products. See [SeatGeek’s 2026 product recap](https://seatgeek.com/blog/2026-product-releases) and [Ask SeatGeek announcement](https://seatgeek.com/press/seatgeek-launches-ask-seatgeek-bringing-conversational-ai-search-to-its-marketplace).
- StubHub published a December 16 user-agreement update, including changes touching postponements, delivery deadlines, and dispute resolution. See [StubHub’s newsroom update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/).
- Vivid Seats is running a 2026 holiday giveaway; no material platform feature launch or pricing change was found in this quick check. See [official giveaway rules](https://www.vividseats.com/holidaygiveaway2026).

### 🚨 Anomalies & Alerts

- **Tracking data gap:** Unique visitors, page views, bounce rate, traffic sources, UTM capture, and conversion counts are unavailable. This prevents a complete funnel dashboard.
- **Conversion instrumentation gap:** GTM is present in the rendered HTML on the homepage, dashboard, compare, watchlist, and venues pages, but no explicit `dataLayer.push` or `gtag` calls were found for signup, watchlist add, comparison, newsletter subscribe, or UTM capture.
- **Price-data outage persists:** All 202 price-history records predate the current window; the newest is 2026-07-24 20:01 UTC. Triggered alerts remain at 0. Do not interpret this as a live pricing or alert success metric.
- **Low first-party activity:** 0 signups and 0 watchlist additions in the current 24-hour window versus small 7-day averages. This is a watch item, not a statistically meaningful growth conclusion.
- Admin endpoints responded successfully (HTTP 200) for stats, users, watchlist, newsletter, alerts, activity, popular-events, drip-stats, and price-history.

### Feed Notes for Other Agents

- Content/SEO: use watchlist-save demand only as a weak interest signal; there is no visitor or page-performance data today.
- Social/Paid/Email/CRO/Growth: do not infer channel performance or funnel conversion from this dashboard; instrumentation needs repair first.
- Product/status: price tracking, price history, alerts, and price-derived recommendations remain unavailable for public claims.
