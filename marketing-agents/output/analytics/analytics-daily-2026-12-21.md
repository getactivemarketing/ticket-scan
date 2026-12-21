## TicketScan Daily Dashboard — 2026-12-21

Reporting window: 2026-12-21 UTC, using the daily admin snapshots available at run time. The admin activity endpoint is a limited recent-activity feed, not a full analytics export.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29/day | ↓ |
| Watchlist Items Added | 1 | 0 | 0.29/day | ↑ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0/day reported | → |

Notes:

- The 7-day averages above are calculated from the activity feed and the `usersThisWeek` admin stat where available; they are directional, not GA-grade metrics.
- No comparison-run event is recorded in the admin activity feed, so comparison volume is unavailable.
- Drip stats returned no sent-email records and 20 pending users with `last_email_sent: 0`.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price history records returned: **50**
- Price-history newest record: **2026-07-24 20:01 UTC**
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

The current admin surface does not expose GA4/GTM export data or UTM attribution.

### Top Pages (24h)

Unavailable from the current API surface. No pageview or bounce-rate endpoint was returned by the admin API.

### Popular Events Being Saved

The `/api/admin/popular-events` feed is event-instance based, so repeated dates for the same tour are listed separately.

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 watchlist items
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 watchlist items
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items

Other events at the same 2-item level include World Cup fixtures at Lincoln Financial Field, Noah Kahan dates, and additional Harry Styles dates.

### Competitor Quick Check

- **SeatGeek:** its Dec. 16, 2026 product recap highlights AI-powered/agentic search, Spotify integration, and a ChatGPT integration for natural-language event and ticket discovery. [SeatGeek — A year of what’s next](https://seatgeek.ca/blog/2026-product-releases)
- **StubHub:** reporting from Dec. 14 says its updated terms make arbitration more burdensome for buyers, including a longer pre-arbitration notice period and customer-paid filing costs; the changes apply to purchases starting in January 2027. [Yahoo Finance summary](https://finance.yahoo.com/media-advertising/articles/stubhub-changes-terms-harder-customers-232058513.html)
- **Vivid Seats:** a Dec. 7 deal roundup lists $30 off orders of $400+ and 15% off a first order, subject to offer restrictions. [Forbes Vetted](https://tollbit.forbes.com/sites/forbes-personal-shopper/article/vivid-seats-coupons/)
- **Regulatory watch:** a federal judge rejected SeatGeek/Vivid Seats’ attempt to block Washington, D.C.’s resale markup law, according to Dec. 11 reporting. [The Washington Post](https://www.washingtonpost.com/dc-md-va/2026/12/11/judge-rejects-seatgeek-vivid-seats-attempt-block-dc-ticket-price-law/)

### 🚨 Anomalies & Alerts

- **P0 data/product alert:** price history has not advanced since July 24, 2026. The tracker endpoint returns 50 historical records, newest at 2026-07-24 20:01 UTC; alerts remain at 0. This confirms the existing product-status warning.
- **P1 lifecycle alert:** drip stats show 20 pending users and no sent-email records. Verify the scheduled campaign and SMTP path before treating the campaign as operational.
- **P1 measurement gap:** unique visitors, traffic sources, UTM capture, top pages, bounce rate, and comparison-run events cannot be validated from the available admin API.
- **P1 copy drift:** `web/public/llms.txt` still claims live price comparison, price history, and price-drop alerts. Several World Cup source strings also contain retired alert language. Public claims should be corrected before the next content crawl.
- **No alert-volume anomaly:** the zero-alert count is expected given the known price-tracking outage, not evidence of healthy alert performance.

### Data Sources Checked

`/api/admin/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`; live homepage HTML and repository tracking references.
