## TicketScan Daily Dashboard — 2026-12-15

**Collection note:** Live admin API checked on 2026-12-15. The API exposes product totals and recent activity, but not visitor/pageview analytics, conversion aggregates, source attribution, or UTM reporting. Those fields are marked **N/A — not instrumented**, not estimated.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.14 | → |
| Watchlist Items Added | 0 | 0 | 0.14 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 | 0 | 0.00 | → |
| Drip Emails Sent | 0 | 0 | 0.00 | → |

The 7-day average is calculated across the seven calendar days Dec 8–14, 2026. The latest recorded signup and watchlist addition were both on Dec 10.

### Totals

- Total registered users: **282**
- Total active watchlist items: **262**
- Total newsletter subscribers (active): **8**
- Total price history records: **202** — latest record: 2026-07-24 20:01 UTC; price tracking remains down per product status.
- Triggered price alerts: **0**

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No traffic-source or UTM endpoint is currently available, and the frontend does not persist UTM parameters.

### Top Pages (24h)

Unavailable. No pageview or bounce-rate aggregate is exposed by the current analytics stack.

### Popular Events Being Tracked

The admin endpoint returns historical watchlist counts, not a date-filtered 24-hour ranking. Top five returned rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 watchlist items
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 watchlist items
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items

The endpoint returns multiple event IDs for the same tour, so these are rows rather than deduplicated performer totals.

### Competitor Activity

- A federal judge rejected SeatGeek and Vivid Seats’ attempt to block Washington, D.C.’s ticket resale price-cap law before it takes effect in 2027. [Washington Post, Dec. 11, 2026](https://www.washingtonpost.com/dc-md-va/2026/12/11/judge-rejects-seatgeek-vivid-seats-attempt-block-dc-ticket-price-law/)
- Vivid Seats announced a transaction support agreement for a comprehensive recapitalization. [Vivid Seats investor release, Nov. 19, 2026](https://vividseats.gcs-web.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive)
- StubHub’s user-agreement revisions, including arbitration/refund language, drew coverage on Dec. 14. [TicketNews, Dec. 14, 2026](https://www.ticketnews.com/2026/12/stubhub-refund-arbitration-user-agreement/)

### 🚨 Anomalies & Alerts

- **Critical data gap:** visitor counts, top pages, bounce rate, comparison runs, traffic sources, UTM attribution, and conversion events cannot be verified from the current implementation.
- **Known product outage:** price history is stale since July 24, 2026; no current price data or price alerts should be reported publicly.
- **Drip campaign flag:** `/api/admin/drip-stats` returned no sent-stat rows and 20 pending users, including users past scheduled send windows.
- **Route check:** `/newsletter` returned HTTP 404 in the live spot-check. Newsletter subscription should be treated as a footer/API capability, not a working standalone page.
- **No fresh activity:** zero signups, watchlist additions, newsletter subscriptions, alerts, or drip sends were recorded on Dec. 14–15.

### Data Consumers

This dashboard is ready for the Content, SEO, Social, Paid Ads, Email, CRO, and Growth agents. Treat unavailable analytics as an instrumentation backlog, not as zero performance.
