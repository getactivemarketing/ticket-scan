# TicketScan Daily Dashboard — 2026-12-20

Run date: 2026-12-20. The admin API does not expose reliable historical analytics for unique visitors, page views, bounce rate, traffic sources, or comparison runs. Database activity below is therefore reported only where the live endpoints support it.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 2 | 0.29/day | ↓ |
| Watchlist Items Added | 0 | 2 | 0.29/day | ↓ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 observed | 0 observed | 0/day | → |

The signup and watchlist figures are database-row activity, not visitor or price-tracking metrics. Yesterday and the seven-day averages are calculated from the dated rows returned by the admin endpoints; the API does not provide a complete daily time series.

## Totals

- Total registered users: **284**
- Total active watchlist items: **264**. These are saved watchlist items, not events with live price tracking.
- Total newsletter subscribers (active): **8**
- Total price-history records returned: **50**; newest record: **2026-07-24 20:01 UTC**. Price tracking remains down; these records must not be used for current pricing claims.
- Active price alerts: **0**; triggered alerts total: **0**

## Traffic Sources (24h)

Not available. No GA/GTM reporting export or source-attributed conversion data is exposed by the checked admin endpoints.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

## Top Pages (24h)

Not available. No pageview or bounce-rate data is exposed by the admin API.

## Popular Events Being Watched

The `popular-events` endpoint is tie-heavy; the top five returned entries all have `watch_count: 2`:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande: The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

These are watchlist records from the admin endpoint, not price-tracking records.

## 🚨 Anomalies & Alerts

- **Critical tracking gap:** GTM loads on the deployed homepage and is wired in the root layout, but signup, watchlist-add, comparison, and newsletter conversion events are not verifiable. No `dataLayer.push` or `gtag` calls were found in `web/src`.
- **Attribution gap:** no UTM capture or persistence was found in the frontend source; traffic-source and campaign-conversion reporting are unavailable.
- **Price-data outage remains active:** the newest price-history row is from July 24, 2026; no current price, trend, alert, or buy-timing conclusions are valid.
- **Drip reporting gap:** `/api/admin/drip-stats` returns an empty `stats` array and 20 pending users, including users beyond scheduled drip windows. Delivery and cron health need an operational check.
- **Low-volume movement:** two signups and two watchlist additions occurred yesterday, followed by no observed activity today. This is too little volume for a growth conclusion.

## Competitor Quick Check

- SeatGeek published a Dec. 16 product roundup emphasizing AI-assisted discovery and partner-side intelligence: <https://seatgeek.com/blog/2026-product-releases>
- StubHub published a Dec. 16 user-agreement update. The company says FanProtect and customer service remain unchanged; this is a policy/trust update, not a new feature launch: <https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/>
- Vivid Seats is actively promoting holiday/rewards messaging and discount offers in December; a recent ad promoted code `VIVID20` for $20 off eligible first purchases. Treat third-party promotion details as time-sensitive: <https://www.sprites.ai/vivid-seats-ads/ad/1112750414509412>

## Feed to Other Agents

- Use event discovery, onsale/presale timing, venue facts, and general fee-checking advice in public copy.
- Do not claim current price tracking, price history, price trends, price-drop alerts, buy/wait/hold calls, or TicketScan price statistics.
- Treat visitor, page, source, funnel, and campaign-performance fields as unavailable until analytics instrumentation and a reporting export exist.

