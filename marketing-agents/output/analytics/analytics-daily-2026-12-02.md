## TicketScan Daily Dashboard — 2026-12-02

Internal report. Live admin API checked 2026-12-02. Activity windows are UTC. The API exposes product records and totals, but not visitor, pageview, bounce-rate, acquisition-source, or comparison-event telemetry.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.14 | ↓ |
| Watchlist Items Added | 0 | 0 | 0 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | N/A | N/A | N/A | — |

Notes: one signup occurred in the rolling seven-day window (Nov 26), hence 1 ÷ 7 = 0.14. Drip stats returned an empty statistics array, so sent volume is unverified rather than assumed to be zero.

### Totals

- Total registered users: **278**
- Total current watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total retained price-history records: **202**

Price history is historical only. The newest record is 2026-07-24 20:01:07 UTC, and all returned records are from Ticketmaster. This confirms the documented tracking outage; it is not current pricing data.

### Traffic Sources (24h)

Unavailable. No Google Analytics/GTM export, visitor endpoint, or UTM persistence/reporting was found.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable. Pageview and bounce-rate data are not exposed by the current admin API or repository analytics integration.

### Popular Events Being Watched

Top five groups from `/api/admin/popular-events`; each currently has 2 watchlist rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York (Sep 4, 2026 instance)
2. Harry Styles: Together, Together — Madison Square Garden, New York (Aug 28, 2026 instance)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
5. Harry Styles: Together, Together — Madison Square Garden, New York (Aug 29, 2026 instance)

The endpoint groups by event ID, so repeated names are separate dated listings rather than one deduplicated event.

### Tracking Validation

- **GTM loading:** PASS on live `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, and `/venues`; container `GTM-T476F9S4` is present.
- **Signup event:** FAIL / unverified. No explicit `dataLayer.push` or equivalent conversion event found.
- **Watchlist-add event:** FAIL / unverified. The product action exists, but no explicit analytics event was found.
- **Price-comparison event:** FAIL / unverified. No explicit analytics event was found; price comparison is also currently not operational as a pricing feature.
- **Newsletter-subscribe event:** FAIL / unverified. No explicit analytics event was found.
- **New-page coverage:** GTM is injected from the root layout, so container coverage is structurally broad; event coverage remains absent.
- **UTM capture:** FAIL / not found in source.

The requested `analytics-tracking` skill is not installed in this environment. Validation used live HTML checks plus repository inspection instead. Full details: [analytics-tracking-validation-2026-12-02.md](analytics-tracking-validation-2026-12-02.md).

### 🚨 Anomalies & Alerts

- **Telemetry gap:** unique visitors, pageviews, bounce rate, traffic sources, comparison runs, and conversion rates cannot be reported.
- **Conversion instrumentation gap:** GTM loads, but no conversion events are pushed. This is the highest-priority analytics defect.
- **Price-tracking outage persists:** 202 historical records remain, with no record newer than July 24; `/api/admin/alerts` returns success with 0 alerts.
- **Drip reporting gap:** `/api/admin/drip-stats` returns an empty stats array and 20 pending users; campaign sends cannot be verified.
- **Low recent activity:** 0 signups, watchlist additions, or newsletter subscriptions in the last 24 hours; latest signup was Nov 26.

### Competitor Quick Check

- **SeatGeek:** its newsroom lists TourIQ, a predictive-pricing-intelligence product, launched Oct 2, plus a Nov 5 growth-and-new-ventures leadership announcement. This is the clearest recent product-positioning signal: [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom).
- **StubHub:** a UK Black Friday promotion ran Nov 27–Dec 2, expiring today; territory and eligibility restrictions apply: [StubHub promotion terms](https://support.stubhub.co.uk/en/support/solutions/articles/80001229315-black-friday-2026-say-yes).
- **Vivid Seats:** no confirmed new product launch surfaced in the check. Its recent official updates focus on Q3 results and recapitalization: [Q3 results](https://vividseats.gcs-web.com/news-releases/news-release-details/vivid-seats-reports-third-quarter-2026-results), [investor releases](https://investors.vividseats.com/investor-relations).

### Feeder Notes

- **Content:** demand signals are concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup listings, but the sample is small and mostly historical.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is wired in.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today’s API totals; the necessary events are not being collected.
