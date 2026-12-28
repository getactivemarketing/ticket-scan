## TicketScan Daily Dashboard — 2026-12-28

**Measurement window:** 2026-12-27 00:00–2026-12-28 00:00 UTC. The current admin/API surface does not expose visitor, pageview, bounce-rate, UTM, or comparison-run analytics, so those fields are **N/A**, not zero.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 0 | 0 | 0.00 | → |
| Watchlist Items Added | 0 | 0 | 0.14 | ↓ |
| Price Comparisons Run | N/A | N/A | N/A | N/A |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 | 0 | 0.00 | → |
| Drip Emails Sent | 0 recorded | 0 recorded | 0.00 recorded | → |

The 7-day watchlist average is based on durable watchlist rows exposed by the admin endpoint. Signup, newsletter, alert, and drip counts are based on the endpoint data available; comparison runs are not durably instrumented.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price history records: **50 returned by the endpoint; full total unavailable**. The newest returned record is **2026-07-24 20:01:07 UTC**.

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No admin endpoint exposes visitors, referrers, UTM parameters, or source-attributed signups.

### Top Pages (24h)

1. N/A — pageview and bounce-rate reporting unavailable
2. N/A — pageview and bounce-rate reporting unavailable
3. N/A — pageview and bounce-rate reporting unavailable
4. N/A — pageview and bounce-rate reporting unavailable
5. N/A — pageview and bounce-rate reporting unavailable

### Popular Events Being Saved

The popular-events endpoint returns tied watch counts, not current demand or price data. Top five returned rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-08-28)
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — **2 saves** (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — **2 saves** (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-08-29)

### 🚨 Anomalies & Alerts

- **Critical tracking gap:** Unique visitors, pageviews, bounce rate, traffic sources, UTM attribution, and comparison runs cannot be reported from the current admin/API surface.
- **Conversion instrumentation:** GTM loads, but no named client-side events were found for signup, watchlist add, comparison, or newsletter subscribe. See [tracking-validation-2026-12-28.md](tracking-validation-2026-12-28.md).
- **Drip campaign:** `/api/admin/drip-stats` returned no sent-stat rows and 20 pending users. Delivery is not evidenced; investigate scheduler/SMTP before counting sends.
- **Price-data gap:** The latest price-history record is from July 24, and `/api/admin/alerts` returned zero rows. Price-history, price-alert, and trend metrics must not be used in public marketing claims.
- **Activity feed limitation:** Only 20 recent activity rows were exposed, with no pagination metadata; it is insufficient for reliable weekly behavior analysis.

### Competitor Quick Check

- **SeatGeek:** No notable new product launch or active official offer was confirmed in today’s scan. Its official offers page currently says no offers are available. [SeatGeek Offers](https://seatgeek.com/seatgeek-tickets/offers)
- **StubHub:** The notable current item is a Dec. 16, 2026 user-agreement update covering postponed events, delivery deadlines, disputes, and arbitration—not a new consumer feature. [StubHub User Agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/)
- **Vivid Seats:** Its official 2026 Holiday Giveaway is running through Jan. 1, 2027. [Official giveaway rules](https://www.vividseats.com/holidaygiveaway2026)

### Data Sources

- Live admin API: `/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`.
- Repository/source inspection: `web/src/app/layout.tsx`, `web/src/components/NewsletterSignup.tsx`, `web/src/lib/api.ts`, and auth/watchlist/compare components.
- Live HTML spot-check: `/`, `/dashboard`, and `/onsales` all returned HTTP 200 and included GTM container `GTM-T476F9S4`.
