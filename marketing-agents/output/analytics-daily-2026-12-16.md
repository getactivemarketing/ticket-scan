## TicketScan Daily Dashboard — 2026-12-16

Reporting window: **2026-12-15 06:00 UTC–2026-12-16 06:00 UTC**. The seven-day average uses the seven complete UTC windows ending at the reporting cutoff. Visitor, attribution, pageview, bounce-rate, and comparison metrics are **N/A** because neither the admin API nor the frontend exposes the required event aggregates.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.14 | ↓* |
| Watchlist Items Added | 0 | 0 | 0.14 | ↓* |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 reported | 0 reported | 0 reported | → |
| Drip Emails Sent | 0 reported | 0 reported | 0 reported | → |

\* The seven-day baseline is one signup and one watchlist add across seven days, so the percentage move is not decision-grade. The latest recorded signup and watchlist add were both on Dec. 10, outside the current window.

### Totals

- Total registered users: **282**
- Total active watchlist items: **262**
- Total newsletter subscribers (active): **8**
- Total price history records: **202**
- Latest price-history record: **2026-07-24 20:01 UTC**

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No source, UTM, visitor, or signup-attribution aggregation is exposed by the supplied admin API, and no UTM persistence was found in the frontend.

### Top Pages (24h)

1. N/A — pageview and bounce-rate data unavailable
2. N/A — pageview and bounce-rate data unavailable
3. N/A — pageview and bounce-rate data unavailable
4. N/A — pageview and bounce-rate data unavailable
5. N/A — pageview and bounce-rate data unavailable

### Popular Events Being Tracked

The API returns a 20-row list, with the first five tied at two watchlist records each:

1. Harry Styles: Together, Together — Madison Square Garden, New York — **2**
2. Harry Styles: Together, Together — Madison Square Garden, New York — **2**
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — **2**
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — **2**
5. Harry Styles: Together, Together — Madison Square Garden, New York — **2**

Do not treat these as unique event titles: the API is ranking event IDs, so multiple dates for Harry Styles appear separately.

### Competitor Quick Check

- **SeatGeek:** Its official newsroom lists TourIQ, a predictive pricing-intelligence product, as a product release from October 2026. That is the clearest recent competitive move relevant to TicketScan’s category. [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom)
- **StubHub:** Its official newsroom has a Dec. 3, 2026 New Year’s Eve planning article and a Dec. 3 “Screens to Stands” fandom feature; no new broad consumer pricing promotion was identified in this scan. [StubHub newsroom](https://newsroom.stubhub.com/)
- **Vivid Seats:** Its current blog is publishing 2027 concert-tour discovery content, while its investor disclosures report a Dec. 8 Nasdaq market-value notice. The latter is a corporate risk signal, not a consumer product change. [Vivid Seats blog](https://www.vividseats.com/blog/) · [Vivid Seats filing](https://investors.vividseats.com/static-files/31ae1ef4-3fc8-491c-b46f-8a1b4645de87)

### 🚨 Anomalies & Alerts

- **Critical — price data gap:** 202 of 202 price-history rows are stale; the latest is July 24, 2026, 145 days before this report. Price-tracking and price-alert metrics must not be used for marketing claims.
- **High — lifecycle gap:** `/api/admin/drip-stats` reports an empty sent-statistics array and **20 pending users**, including users 30+ days old, all with `last_email_sent: 0`. Verify the cron and delivery logging.
- **High — conversion tracking gap:** GTM loads, but no explicit signup, watchlist-add, comparison, or newsletter conversion events are pushed to `dataLayer`. The live API activity feed records signups, watchlist adds, and newsletters only; it does not record comparisons.
- **High — attribution gap:** No UTM capture/persistence was found in the frontend, and the admin API has no traffic-source report.
- **Watchlist activation:** 282 registered users and 262 watchlist rows exist, but no signup or watchlist-add activity occurred in the current 24-hour window. The last observed pair occurred on Dec. 10.
- **Data-quality note:** `/api/admin/activity` returns only 20 recent records and has no pagination in the response, so it cannot support a complete seven-day activity audit.

### Feed Notes for Other Agents

- Content/Social: use the tied event leaders only as directional interest signals; avoid calling one title the clear winner.
- SEO/Paid/Email/CRO: visitor, source, page, bounce, comparison, and attributed-conversion metrics are unavailable until event instrumentation and an aggregation endpoint exist.
- Growth: prioritize the signup-to-watchlist activation path and investigate why 20 drip users remain pending, including cohorts older than 30 days.
- Product status: price tracking, price history, price trends, buy/wait/hold calls, and price-drop alerts remain unavailable for public claims.
