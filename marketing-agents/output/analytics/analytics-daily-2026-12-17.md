# TicketScan Daily Dashboard — 2026-12-17

Run time: 2026-12-17. Source window: the available admin API data; the API does not expose a reliable analytics time series for visitors, page views, bounce rate, or traffic-source attribution.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0* | 0* | 0* | → |
| Watchlist Items Added | 0* | 0* | 0* | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0* | 0* | 0* | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

\* No qualifying records appear in the admin activity feed through the latest observed activity on 2026-12-10. These are operational counts, not GA/GTM visitor metrics. The admin API does not provide a historical daily series, so the 7-day values are marked zero only where the available activity data supports no observed activity; otherwise use N/A.

## Totals

- Total registered users: **282**
- Total active watchlist items: **262** (the product status says these are watchlist items, not live price tracking)
- Total newsletter subscribers (active): **8**
- Total price history records returned: **50** in the endpoint response; latest record is 2026-07-24 20:01 UTC. This is a stale API sample, not current tracking.
- Active price alerts: **0**; triggered alerts total: **0**

## Traffic Sources (24h)

Not available. No GA/GTM reporting export or source-attributed conversion data is exposed in the checked admin endpoints.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

## Top Pages (24h)

Not available. No pageview or bounce-rate data is exposed by the admin API, and the current GTM implementation has no verified custom event stream to reconstruct these metrics.

## Popular Events Being Watched

The `popular-events` endpoint currently returns a tie-heavy list with `watch_count: 2`. Representative top entries are:

1. Harry Styles: Together, Together — Madison Square Garden, New York
2. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn
3. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
4. World Cup: Match 68 Group L — Croatia vs Ghana — Lincoln Financial Field, Philadelphia
5. Noah Kahan: The Great Divide Tour — Kia Center, Orlando / Citi Field, Queens

These are watchlist records from the admin endpoint, not price-tracking records.

## 🚨 Anomalies & Alerts

- **Critical tracking gap:** GTM loads on sampled live pages, but source review and `docs/HANDOFF.md` indicate no custom conversion events are being pushed. Signup, watchlist-add, price-comparison, newsletter-subscribe, and outbound-click conversions are therefore unverified.
- **Data freshness gap:** the latest price-history record returned is 2026-07-24. Price tracking remains down per product status; do not use these records for current claims or recommendations.
- **Drip campaign gap:** `/api/admin/drip-stats` returns an empty `stats` array, while 20 users are listed as pending, including users 7+ days old. This warrants an operational check of the cron/email path.
- **Activity gap:** the latest activity record is 2026-12-10, leaving no observed admin activity for the last six calendar days.
- **Data quality note:** the popular-events endpoint is dominated by events with the same watch count, so it is a tie list rather than a meaningful ranking.

## Competitor Quick Check

- SeatGeek published “A year of what’s next” on 2026-12-16, highlighting conversational ticket discovery and its TourIQ predictive-pricing product launched in October. This is notable product-positioning pressure around discovery and intelligence. [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom) · [SeatGeek product roundup](https://seatgeek.com/blog/2026-product-releases)
- Vivid Seats promotions remain visible in current third-party ad/coupon monitoring, including a reported VIVID20 offer for $20 off qualifying orders. Treat as a competitor promotion signal, not a verified universal offer. [Vivid Seats ad record](https://www.sprites.ai/vivid-seats-ads/ad/1112750414509412) · [offer monitoring](https://couponwarden.com/coupons/vivid-seats/)
- No comparably fresh, primary-source North American StubHub promotion or product-launch item was confirmed in this pass. StubHub’s recent AI-powered Distribution Manager launch is older background, not a new daily alert.

## Feed to Other Agents

- Use event discovery, onsale/presale timing, venue facts, and general fee-checking advice in public copy.
- Do not claim current price tracking, price history, price trends, price-drop alerts, buy/wait/hold calls, or TicketScan price statistics.
- Fix conversion instrumentation before using funnel, source, page-performance, or campaign ROAS conclusions.
