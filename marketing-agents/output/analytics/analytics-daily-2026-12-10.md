## TicketScan Daily Dashboard — 2026-12-10

Internal report. Data pulled from the deployed admin API on 2026-12-10 at 11:00 UTC. Activity windows are UTC: the 24-hour window is 2026-12-09 11:00–2026-12-10 11:00. The API exposes a rolling seven-day signup count, but not daily historical aggregates for most metrics.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 0 | 0.43 | ↑ |
| Watchlist Items Added | 1 | 0 | 0.14* | ↑ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

\* Watchlist average is an activity-derived estimate from the available recent activity feed, not a server-provided seven-day aggregate. The signup average is `usersThisWeek` (3) divided by 7.

The admin API does not expose visitor, pageview, comparison-event, or daily historical aggregation data. Do not infer traffic or conversion rates from these figures.

### Totals

- Total registered users: **282**
- Total current watchlist items: **262**
- Total active newsletter subscribers: **8**
- Total price-history records: **202**

Price history is historical only: the newest record returned is **2026-07-24 20:01 UTC**. It is not current pricing data and must not be used for marketing claims.

### Traffic Sources (24h)

Unavailable. No Google Analytics export, visitor-source endpoint, or UTM persistence/reporting was found.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable. Pageviews and bounce rate are not exposed by the admin API or a connected analytics export.

### Popular Events Being Watched

The top five rows from `/api/admin/popular-events` all have two watchlist rows. Repeated names are separate event IDs/dates, not unique users:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

- GTM container: **PASS** on `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, `/venues`, and `/watchlist`; live HTML contains `GTM-T476F9S4`.
- Signup event: **FAIL / unverified** — no explicit `dataLayer.push` or equivalent call found in `web/src`.
- Watchlist-add event: **FAIL / unverified** — the action exists, but no explicit analytics event was found.
- Price-comparison event: **FAIL / unverified** — no explicit analytics event was found; current price tracking remains unavailable.
- Newsletter-subscribe event: **FAIL / unverified** — no explicit analytics event was found.
- UTM capture: **FAIL / not found** — no `utm_` capture or persistence implementation was found.
- New-page coverage: **PASS for the container / PARTIAL for events** — GTM is injected from the shared layout, but conversion instrumentation is absent.

Full validation log: [tracking-validation-2026-12-10.md](tracking-validation-2026-12-10.md).

### Competitor Quick Check

- **SeatGeek:** Its newsroom lists TourIQ, a predictive pricing-intelligence product, as an October 2026 product release; no newer product launch or promotion surfaced in today’s check. See [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom).
- **StubHub:** Its newsroom’s latest visible items are seasonal planning/editorial posts and a November Big 12 distribution partnership; no new December feature or broad promotion surfaced. See [StubHub newsroom](https://newsroom.stubhub.com/).
- **Vivid Seats:** The notable recent company event is its November 19 recapitalization support agreement, not a consumer product launch. See [Vivid Seats announcement](https://investors.vividseats.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive).

### 🚨 Anomalies & Alerts

- **Telemetry gap:** unique visitors, pageviews, bounce rate, traffic sources, comparisons, and conversion rates remain unavailable.
- **Conversion instrumentation gap:** GTM loads, but signup, watchlist, comparison, and newsletter events are not explicitly sent. This is the highest-priority analytics defect.
- **Small-sample activity spike:** 1 signup and 1 watchlist addition occurred in the last 24 hours versus 0 yesterday. This is above the tiny rolling baseline but is not sufficient to call a growth trend.
- **Price-tracking outage persists:** 202 historical records remain, newest record 2026-07-24; 0 alerts are recorded. Do not use price intelligence in marketing copy.
- **Drip campaign idle:** `/api/admin/drip-stats` reports 0 sends and 20 pending users, including users more than 30 days from signup. Verify cron and SMTP delivery before relying on campaign performance.

### Feeder Notes

- **Content:** watchlist interest is concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup events, with each top row representing only two watchlist rows.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is connected.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today’s API totals.
- **Engineering priority:** add typed `dataLayer.push` events, persist UTM parameters, expose daily aggregates, and verify drip execution.
