# TicketScan Daily Dashboard — 2026-12-18

Run time: 2026-12-18. Rolling 24-hour window: 2026-12-17 11:00 UTC–2026-12-18 11:00 UTC. The admin API does not expose reliable historical analytics for visitors, page views, bounce rate, traffic sources, or comparison runs.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 0 | 0.14/day | ↑ |
| Watchlist Items Added | 1 | 0 | 0.14/day | ↑ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 | 0 | 0/day | → |

The signup and watchlist counts are database-row activity, not visitor or price-tracking metrics. The 7-day averages are calculated from the available admin records in the rolling seven-day window.

## Totals

- Total registered users: **283**
- Total active watchlist items: **263**. These are watchlist items, not events with live price tracking.
- Total newsletter subscribers (active): **8**
- Total price history records returned: **50**; latest record: **2026-07-24 20:01 UTC**. Price tracking remains down and these records must not be used for current claims.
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

The `popular-events` endpoint is tie-heavy; the top entries all have `watch_count: 2`. Representative entries:

1. Harry Styles: Together, Together — Madison Square Garden, New York
2. Ariana Grande: The Eternal Sunshine Tour — Barclays Center, Brooklyn
3. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
4. World Cup: Match 68 Group L — Croatia vs Ghana — Lincoln Financial Field, Philadelphia
5. Noah Kahan: The Great Divide Tour — Kia Center, Orlando / Citi Field, Queens

These are watchlist records from the admin endpoint, not price-tracking records.

## 🚨 Anomalies & Alerts

- **Critical tracking gap:** GTM loads on all six sampled live routes, but signup, watchlist-add, price-comparison, and newsletter-subscribe conversion events are not verifiable. No `dataLayer.push` or `gtag` instrumentation was found in the frontend source.
- **Attribution gap:** UTM capture/persistence is not present in the frontend source, so traffic-source and campaign conversion reporting are unavailable.
- **Price-data outage remains active:** the latest price-history row is from 2026-07-24; no current price, trend, alert, or buy-timing conclusions are valid.
- **Drip reporting gap:** `/api/admin/drip-stats` returns an empty `stats` array and 20 pending users, including users beyond scheduled drip windows. Delivery/cron health needs an operational check.
- **Low-volume movement:** one signup and one watchlist addition occurred in the 24-hour window after no observed activity yesterday. This is a real database change, but too little volume for a meaningful growth conclusion.

## Competitor Quick Check

- SeatGeek published a 2026 product roundup on Dec. 16, emphasizing AI-assisted discovery and partner-side intelligence. This is notable positioning pressure around discovery and data products. [SeatGeek product roundup](https://seatgeek.com/blog/2026-product-releases)
- StubHub is facing fresh scrutiny over updated arbitration terms that shift the cost of initiating arbitration to customers for purchases after Jan. 7. This is a trust/policy signal, not a feature launch. [NBC News report](https://www.nbcnewyork.com/news/national-international/stubhub-changes-terms-harder-customers-dispute-policies/6584846/)
- Vivid Seats announced a comprehensive recapitalization support agreement in November and remains in a notable corporate-transition period. [Vivid Seats announcement](https://vividseats.gcs-web.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive)

## Feed to Other Agents

- Use event discovery, onsale/presale timing, venue facts, and general fee-checking advice in public copy.
- Do not claim current price tracking, price history, price trends, price-drop alerts, buy/wait/hold calls, or TicketScan price statistics.
- Treat visitor, page, source, funnel, and campaign-performance fields as unavailable until analytics instrumentation and a reporting export exist.

