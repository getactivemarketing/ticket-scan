# TicketScan Daily Dashboard — 2026-12-31

Run time: 2026-12-31 11:00 UTC. Rolling 24-hour window: 2026-12-30 11:00 UTC–2026-12-31 11:00 UTC. The admin API does not expose reliable historical analytics for visitors, page views, bounce rate, traffic sources, or comparison runs; those fields are reported as unavailable rather than inferred.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 0 | 0.14/day | ↑ |
| Watchlist Items Added | 0 | 0 | 0/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 | 0 | 0/day | → |

The database-backed counts use the admin records available in seven consecutive 24-hour windows ending at the report cutoff. “Watchlist items” are database rows, not events with live price tracking.

## Totals

- Total registered users: **285**
- Total active watchlist items: **265**. These are watchlist items, not events with live price tracking.
- Total newsletter subscribers (active): **8**
- Total price history records returned: **50**; newest record: **2026-07-24 20:01 UTC**. Price tracking remains down; these rows must not be used for current price claims.
- Triggered price alerts total: **0**; active target-price watchlist rows: **0**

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

The endpoint is tie-heavy; the leading records all have `watch_count: 2`. These are watchlist records, not price-tracking records.

1. Harry Styles: Together, Together — Madison Square Garden, New York
2. Harry Styles: Together, Together — Madison Square Garden, New York
3. Ariana Grande: The Eternal Sunshine Tour — Barclays Center, Brooklyn
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
5. Harry Styles: Together, Together — Madison Square Garden, New York

## 🚨 Anomalies & Alerts

- **Critical tracking gap:** GTM loads on all six sampled live routes, but signup, watchlist-add, price-comparison, and newsletter-subscribe events are not verifiable. No first-party `dataLayer.push`/`gtag` conversion instrumentation was found in the frontend source.
- **Attribution gap:** UTM capture or persistence was not found in the frontend source. Traffic-source and campaign conversion reporting remain unavailable.
- **Price-data outage remains active:** the latest price-history row is from 2026-07-24, with no triggered alerts. Do not make current price, trend, alert, or buy-timing claims.
- **Drip reporting gap:** `/api/admin/drip-stats` returned an empty sent-statistics array and 20 pending users, including users beyond the scheduled 3/7/14/21/30-day windows. Delivery and cron health need an operational check.
- **Low-volume movement:** one signup occurred after zero signups in the prior 24-hour window. This is a real database-row change, but too little volume for a meaningful growth conclusion.

## Competitor Quick Check

- **SeatGeek:** its Dec. 16 year-in-review highlights ChatGPT discovery, TourIQ predictive intelligence for promoters, and additional partner/product expansion. This is meaningful discovery and data-product positioning pressure. [SeatGeek: A year of what’s next](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** its Dec. 16 user-agreement update is a consumer-trust/policy development rather than a feature launch. StubHub’s Sept. 30 pricing explainer also emphasizes all-in pricing and seller-set prices. [User Agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/), [pricing explainer](https://newsroom.stubhub.com/2026/09/30/how-stubhub-pricing-works/)
- **Vivid Seats:** the clearest current promotional signal found was a third-party Dec. 7 roundup listing discounts; treat it as a promotion to verify before using in public copy, not as a confirmed evergreen offer. [Forbes Vetted roundup](https://tollbit.forbes.com/sites/forbes-personal-shopper/article/vivid-seats-coupons/)

## Feed to Other Agents

- Use event discovery, onsale/presale timing, venue facts, and general fee-checking advice in public copy.
- Do not claim current price tracking, price history, price trends, price-drop alerts, buy/wait/hold calls, or TicketScan price statistics.
- Treat visitor, page, source, funnel, and campaign-performance fields as unavailable until analytics instrumentation and a reporting export exist.

