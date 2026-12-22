## TicketScan Daily Dashboard — 2026-12-22

Reporting window: 2026-12-22 UTC through 08:35 UTC. Yesterday means 2026-12-21 UTC. The admin activity endpoint is a capped recent-activity feed, not a full GA4 export.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29/day | → |
| Watchlist Items Added | 0 | 1 | 0.43/day | ↓ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0/day reported | → |

The seven-day averages for signups and watchlist additions use the activity records visible for 2026-12-15 through 2026-12-21, divided by seven. Comparison volume, visitors, sources, and page metrics are not exposed by the current admin API.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Price-history records: **50 returned by the current capped endpoint**; newest returned record is **2026-07-24 20:01 UTC**. This is stale historical data, not current price intelligence.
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

No GA4 export, UTM persistence, or source-attribution report is available through the checked admin endpoints.

### Top Pages (24h)

Unavailable. The current admin API exposes no pageview or bounce-rate data.

### Popular Events Being Saved

The production `/api/admin/popular-events` feed returned a tie at two watchlist items. These are saved events, not events with live price tracking.

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 watchlist items
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 watchlist items
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items

### Competitor Quick Check

- **SeatGeek:** Its Dec. 16, 2026 official product recap highlights agentic/natural-language search, Spotify integration, ChatGPT discovery, and its TourIQ predictive intelligence product. The main strategic signal is distribution inside discovery surfaces, not merely another marketplace feature. [SeatGeek product recap](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** Its Dec. 16, 2026 newsroom update explains changes to the User Agreement, including the dispute-resolution section. This is a consumer-trust and policy-watch item, not a new product launch. [StubHub User Agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/)
- **Vivid Seats:** No new consumer product launch or current promotion was verified in this check. A notable corporate item is its Dec. 11 Nasdaq non-compliance filing concerning market value of publicly held shares; this is not marketing copy, but it is worth monitoring. [Vivid Seats 8-K](https://investors.vividseats.com/static-files/31ae1ef4-3fc8-491c-b46f-8a1b4645de87)

### 🚨 Anomalies & Alerts

- **P0 data/product alert:** Price history remains stale at July 24, 2026, and alerts remain at zero. This confirms the existing product-status warning; do not use TicketScan price data or alert claims publicly.
- **P1 lifecycle alert:** `/api/admin/drip-stats` returned no sent-email rows and 20 pending users. The oldest pending sample is 71 days from signup with `last_email_sent: 0`; verify cron execution, SMTP, and delivery logging.
- **P1 measurement gap:** Unique visitors, traffic sources, UTM capture, top pages, bounce rate, and comparison-run events cannot be validated from the current API surface.
- **P1 conversion instrumentation gap:** GTM loads on five spot-checked routes, but no explicit frontend `dataLayer.push` calls were found for signup, watchlist add, comparison, or newsletter subscription.
- **P1 copy drift:** Existing public source files still contain retired price-comparison/alert language in places, including generated/public copy. Keep marketing output within `PRODUCT-STATUS.md` until the copy audit is complete.
- **Low-volume growth:** No new signup or watchlist activity was recorded in the current UTC window. This is a small sample, not a statistically meaningful demand conclusion.

### Data Sources Checked

`/api/admin/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`; live HTML on `/`, `/dashboard`, `/compare`, `/venues/metlife-stadium`, and `/onsales`; repository GTM and conversion-event references.

