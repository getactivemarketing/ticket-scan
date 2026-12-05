## TicketScan Daily Dashboard — 2026-12-05

Internal report. Data pulled from the deployed admin API on 2026-12-05. Daily activity windows are UTC. The API exposes rolling seven-day signup activity, but not daily historical aggregates for most metrics.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.14 | ↓ |
| Watchlist Items Added | 0 | 0 | 0 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

Notes: the admin API has no visitor, pageview, comparison-event, or daily historical aggregation endpoint. The seven-day signup average is the API's `usersThisWeek` value (1) divided by 7. Watchlist and newsletter additions are 0 in the available activity window. Drip stats are empty, with no sends reported.

### Totals

- Total registered users: **279**
- Total current watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total price-history records: **202**

Price history is historical only: the newest record is **2026-07-24 20:01 UTC**, and all 202 records are from the documented outage period. It is not current pricing data.

### Traffic Sources (24h)

Unavailable. No Google Analytics/GTM event export, visitor-source endpoint, or UTM persistence was found in the current integration.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable. Pageviews and bounce rate are not exposed by the admin API or connected analytics export.

### Popular Events Being Watched

Top five rows from `/api/admin/popular-events`; each currently has 2 watchlist rows. Repeated names are separate event IDs/dates, not unique visitors:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

- GTM container: **PASS** on `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, and `/venues`; `GTM-T476F9S4` is present in live HTML.
- Signup event: **FAIL / unverified** — no explicit `dataLayer.push` or equivalent event found.
- Watchlist-add event: **FAIL / unverified** — no explicit analytics event found.
- Price-comparison event: **FAIL / unverified** — no explicit analytics event found; price tracking/comparison remains unavailable.
- Newsletter-subscribe event: **FAIL / unverified** — no explicit analytics event found.
- UTM capture: **FAIL / not found** — no `utm_` capture or persistence implementation found.
- New-page coverage: **PASS for the container / PARTIAL for events** — GTM is injected from the shared layout, but conversion instrumentation is absent.

Full validation log: [tracking-validation-2026-12-05.md](tracking-validation-2026-12-05.md).

### Competitor Quick Check

Firecrawl searches on 2026-12-05 for recent SeatGeek, StubHub, and Vivid Seats feature launches, pricing changes, promotions, or PR returned no current actionable announcement. The SeatGeek query returned one unrelated/stale 2023 all-in-pricing article; it is not a current competitor signal. Raw search artifacts are in `.firecrawl/search-seatgeek-2026-12-05.json`; the StubHub and Vivid Seats searches returned no result file.

### 🚨 Anomalies & Alerts

- **Telemetry gap:** unique visitors, pageviews, bounce rate, traffic source, comparisons, and conversion rates cannot be reported.
- **Conversion instrumentation gap:** GTM loads, but signup, watchlist, comparison, and newsletter events are not explicitly sent. This is the highest-priority analytics defect.
- **Price-tracking outage persists:** 202 historical records remain, newest record 2026-07-24; 0 alerts are recorded. Do not use price intelligence in marketing claims.
- **Drip campaign idle:** `/api/admin/drip-stats` reports 0 sends and 20 pending users, including users more than 30 days from signup. Verify cron and SMTP delivery before relying on campaign performance.
- **Low recent activity:** 0 signups, watchlist additions, or newsletter subscriptions in the latest 24-hour window. One signup occurred in the rolling seven-day window.

### Feeder Notes

- **Content:** directional watchlist signals are concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and a small sample of older event dates.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is connected.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today's API totals.
- **Engineering priority:** add typed `dataLayer.push` events, persist UTM parameters, expose daily aggregates, and verify drip execution.
