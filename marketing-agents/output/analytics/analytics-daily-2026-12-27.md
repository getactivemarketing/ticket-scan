## TicketScan Daily Dashboard — 2026-12-27

**Measurement window:** 2026-12-26 11:00 UTC–2026-12-27 11:00 UTC. The API has no visitor/pageview analytics endpoint, so traffic and funnel fields below are marked **N/A**, not zero.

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

The 7-day average uses the seven complete UTC dates 2026-12-20 through 2026-12-26. “Yesterday” is 2026-12-25 11:00 UTC–2026-12-26 11:00 UTC. The watchlist average is based on the durable watchlist rows; other product actions are not durably instrumented for this report.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price history records: **202** historical records; newest record is **2026-07-24 20:01:07 UTC**. This is a stale data-health count, not current pricing coverage.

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

### Popular Events Saved in Watchlists

The popular-events endpoint returns tied counts rather than current demand or price data. Top five returned rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-08-28)
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — **2 saves** (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — **2 saves** (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York — **2 saves** (2026-08-29)

### 🚨 Anomalies & Alerts

- **Tracking gap:** Unique visitors, pageviews, bounce rate, traffic sources, UTM attribution, and comparison runs cannot be reported from the current admin/API surface.
- **Conversion instrumentation:** GTM is present, but signup, watchlist-add, newsletter, and comparison events have no first-party `dataLayer.push`/`gtag()` implementation found in `web/src`. See [tracking-validation-2026-12-27.md](../tracking-validation-2026-12-27.md).
- **Drip campaign:** `/api/admin/drip-stats` returned no sent-stat rows while returning 20 pending users. Delivery is not evidenced; investigate the scheduler/SMTP path before counting sends.
- **Price-data gap:** 202 records exist, but none have been recorded since July 24. Price-history and price-alert metrics must not be used in public marketing claims.
- **Activity endpoint is incomplete:** only 20 recent activity rows are exposed, with no pagination parameters surfaced in the response. It is insufficient for reliable weekly behavior analysis.

### Competitor Quick Check

- **SeatGeek:** its year-end product post highlights 2026 releases and a broader “intelligent system” for fans and partners; no directly comparable consumer feature launch was confirmed in this check. [SeatGeek: A year of what’s next](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** the most material current item is consumer-protection risk, not a product launch: Senator Schumer publicly challenged planned arbitration/refund-term changes reported to take effect January 8, 2027. [Senate Democratic Caucus statement](https://www.democrats.senate.gov/newsroom/press-releases/leader-schumer-blasts-stubhub-for-trying-to-price-fans-out-of-justice-demands-ticketing-giant-immediately-scrap-new-rules-that-make-wronged-consumers-pay-more-and-wait-longer-to-fight-back)
- **Vivid Seats:** its official holiday giveaway runs through January 1, 2027. Separately, the company disclosed a Nasdaq market-value compliance notice and recapitalization risk—worth monitoring, but not a consumer product change. [Official giveaway rules](https://www.vividseats.com/holidaygiveaway2026), [SEC filing](https://www.sec.gov/Archives/edgar/data/1856031/000119312526494647/seat-20261208.htm)

### Data Sources

- Live admin API: `/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`.
- Repository/source inspection: `web/src/app/layout.tsx`, `web/src/components/NewsletterSignup.tsx`, `web/src/lib/api.ts`.
- Live HTML spot-check: homepage, dashboard, compare, and a venue URL. GTM container `GTM-T476F9S4` was present in each response; the venue URL returned HTTP 404.
