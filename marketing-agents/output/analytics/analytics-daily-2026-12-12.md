## TicketScan Daily Dashboard — 2026-12-12

Internal report. Live data pulled from the deployed admin API on 2026-12-12. Activity comparisons use UTC rolling windows; the API does not expose daily historical aggregates for most metrics.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.43 | → |
| Watchlist Items Added | 0 | 0 | 0.14* | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

\* Watchlist average is an activity-derived estimate: one watchlist addition appears in the available seven-day activity window, divided by seven. Signup average is the server's `usersThisWeek` value (3) divided by seven. The API does not expose visitor, pageview, comparison-event, or daily historical aggregates.

### Totals

- Total registered users: **282**
- Total current watchlist items: **262**
- Total active newsletter subscribers: **8**
- Total price history records returned with `limit=10000`: **202**

Price history is historical only. The newest record is **2026-07-24 20:01 UTC**; it is not current pricing data and must not be used for marketing claims.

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

The top five rows from `/api/admin/popular-events` each have two watchlist rows. Repeated names are separate event IDs/dates, not unique users:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

- GTM container: **PASS** on `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, `/venues`, and `/watchlist`; live HTML contains `GTM-T476F9S4`.
- Signup, watchlist-add, price-comparison, and newsletter-subscribe events: **FAIL / unverified** — no explicit `dataLayer.push`, `gtag()`, or equivalent calls were found in `web/src`.
- UTM capture: **FAIL / not found** — no `utm_` capture or persistence implementation was found.
- New-page coverage: **PASS for the container / PARTIAL for events** — GTM is injected from the shared layout, but conversion instrumentation is absent.

Full validation log: [tracking-validation-2026-12-12.md](tracking-validation-2026-12-12.md).

### Competitor Quick Check

- **SeatGeek:** The official newsroom currently shows no December product release; its latest listed company update is November 5 and TourIQ launched October 2. Its official promo page currently advertises code `SEATGEEK10`: $10 off an in-app purchase over $150 for first-time purchasers. [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom), [SeatGeek promo page](https://seatgeek.com/promo-code)
- **StubHub:** The newsroom's latest visible December item is a December 3 New Year's Eve planning article; no new December product launch or broad promotion surfaced. [StubHub newsroom](https://newsroom.stubhub.com/), [latest December item](https://newsroom.stubhub.com/2026/12/03/new-years-eve-event-planning-why-it-pays-to-start-your-search-early/)
- **Vivid Seats:** The notable December 11 filing concerns Nasdaq market-value compliance and the previously announced recapitalization, not a consumer product launch or promotion. [Vivid Seats Form 8-K](https://investors.vividseats.com/static-files/31ae1ef4-3fc8-491c-b46f-8a1b4645de87)

### 🚨 Anomalies & Alerts

- **Telemetry gap:** Unique visitors, pageviews, bounce rate, traffic sources, comparisons, and conversion rates remain unavailable.
- **Conversion instrumentation gap:** GTM loads, but signup, watchlist, comparison, and newsletter events are not explicitly sent. This remains the highest-priority analytics defect.
- **Activity pause:** No signup, watchlist, newsletter, or alert activity appears in the latest 24-hour window. This is a measured zero, not evidence of zero site traffic because visitor telemetry is unavailable.
- **Price-tracking outage persists:** 202 historical records are present, newest 2026-07-24; zero alerts are recorded. Do not use price intelligence in marketing copy.
- **Drip campaign idle:** `/api/admin/drip-stats` reports zero sends and 20 pending users, including users more than 30 days from signup. Verify cron and SMTP delivery before relying on campaign performance.

### Feeder Notes

- **Content:** watchlist interest is concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup events; each top row represents only two watchlist rows.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is connected.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today's API totals.
- **Engineering priority:** add typed `dataLayer.push` events, persist UTM parameters, expose daily aggregates, and verify drip execution.
