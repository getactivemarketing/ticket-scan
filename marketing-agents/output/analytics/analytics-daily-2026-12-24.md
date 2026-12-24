## TicketScan Daily Dashboard — 2026-12-24

Data collection time: 2026-12-24, America/New_York. Production admin API responses were live and successful. “Today” and “Yesterday” use UTC date buckets; the 7-day average uses Dec 18–24 inclusive divided by seven. Visitor, pageview, source, bounce, UTM, and comparison-run data are not exposed by the current admin API.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29/day | → |
| Watchlist Items Added | 0 | 0 | 0.29/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00/day | → |
| Price Alerts Triggered | 0 | 0 | 0.00/day | → |
| Drip Emails Sent | 0 reported | 0 reported | 0.00/day reported | → |

The 7-day signup and watchlist averages are based on two records each, both dated Dec 18–21. Drip stats returned no sent rows; the endpoint does not provide a daily send history.

### Totals

- Total registered users: **284**
- Total watchlist items: **265**
- Total active newsletter subscribers: **8**
- Total price-history records: **202**; newest record is **2026-07-24 20:01 UTC**
- Triggered price alerts on record: **0**

Watchlist totals are saved events, not events with live price tracking.

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No GA4/GTM export, UTM persistence, or source-attribution report is connected to this agent.

### Top Pages (24h)

Unavailable. The current admin API exposes no pageview or bounce-rate data.

### Popular Events Being Saved

The production `/api/admin/popular-events` feed returned a tie at two watchlist items per event instance:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 watchlist items
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 watchlist items
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist items

### Competitor Quick Check

- **SeatGeek:** Its Dec. 16 product recap highlights agentic/natural-language search, Spotify integration, ChatGPT discovery, and TourIQ predictive intelligence. The key strategic signal is distribution inside discovery surfaces. [SeatGeek — A year of what’s next](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** Published a Dec. 16 User Agreement update covering postponed events, delivery deadlines, and dispute resolution. This is a consumer-trust/policy watch item, not a product launch. [StubHub User Agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/)
- **Vivid Seats:** A current holiday giveaway is running through Jan. 1, 2027; no comparable official product launch was verified in this quick check. [Vivid Seats holiday giveaway rules](https://www.vividseats.com/holidaygiveaway2026)

### 🚨 Anomalies & Alerts

- **P0 data/product alert:** Price history remains stale at July 24, 2026, and alerts remain at zero. Do not use TicketScan price data, price-history, or alert claims in public marketing.
- **P1 lifecycle alert:** `/api/admin/drip-stats` returned no sent-email rows and 20 pending users, all with `last_email_sent: 0` in the returned sample. Verify cron execution, SMTP, and delivery logging.
- **P1 measurement gap:** Unique visitors, traffic sources, UTM capture, top pages, bounce rate, and comparison-run events cannot be validated from the current API surface.
- **P1 conversion instrumentation gap:** GTM loads on seven sampled routes, but no explicit frontend `dataLayer.push` calls were found for signup, watchlist add, comparison, or newsletter subscription. See the validation log.
- **Low-volume growth:** No new signup, watchlist, newsletter, or alert activity was recorded in today’s UTC bucket. This is a small sample, not a demand conclusion.

### Data Sources Checked

`/api/admin/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`; live HTML on `/`, `/dashboard`, `/compare`, `/watchlist`, `/login`, `/blog`, and `/world-cup-2026`; repository GTM and conversion-event references.
