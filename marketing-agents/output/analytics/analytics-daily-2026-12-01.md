## TicketScan Daily Dashboard — 2026-12-01

Internal report. Data pulled from the deployed admin API on 2026-12-01. Daily windows are UTC; the API's `usersThisWeek` value is its rolling seven-day window.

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

Notes: the API exposes no visitor or comparison-event stream. The seven-day signup average is 1 rolling-seven-day signup ÷ 7. Watchlist, newsletter, alert, and drip values are zero based on the available records and endpoint totals.

### Totals

- Total registered users: **278**
- Total current watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total retained price-history records: **202**

Price history is historical only: the newest record is 2026-07-24 20:01 UTC, and all 202 records are from Ticketmaster. This confirms the documented tracking outage; it is not current pricing data.

### Traffic Sources (24h)

Unavailable. No Google Analytics/GTM event export or visitor-source endpoint is connected to the agent. UTM capture was not found in the frontend or backend source.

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

Top five groups from `/api/admin/popular-events`; each has 2 watchlist rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04 instance)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28 instance)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29 instance)

The endpoint groups by event ID, so repeated event names are separate dated listings rather than one deduplicated event.

### Tracking Validation

- **GTM loading:** PASS in live HTML for `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, and `/venues`; container `GTM-T476F9S4` is present.
- **Signup event:** FAIL / unverified. No `dataLayer.push` or equivalent conversion call found.
- **Watchlist-add event:** FAIL / unverified. The product action exists, but no analytics event instrumentation was found.
- **Price-comparison event:** FAIL / unverified. The comparison API exists, but no analytics event instrumentation was found; price comparison is also currently not operational as a pricing feature.
- **Newsletter-subscribe event:** FAIL / unverified. The subscription API exists, but no analytics event instrumentation was found.
- **New-page coverage:** GTM is injected from the root layout, so route coverage is structurally broad; event coverage remains absent.
- **UTM capture:** FAIL / not found in source.

The requested `analytics-tracking` skill is not installed in this environment. This validation used live HTML checks plus repository inspection instead.

### 🚨 Anomalies & Alerts

- **Telemetry gap:** unique visitors, pageviews, bounce rate, traffic source, comparison runs, and conversion rates cannot be reported.
- **Conversion instrumentation gap:** GTM loads, but no conversion events are pushed. This is the highest-priority analytics defect.
- **Price-tracking outage persists:** 202 historical records remain, with no record newer than July 24; `/api/admin/alerts` returns 200 with 0 alerts.
- **Drip campaign is idle:** `/api/admin/drip-stats` reports 0 sent emails and 20 pending users in its response sample.
- **Low recent activity:** 0 signups, watchlist additions, or newsletter subscriptions in the last 24 hours; the latest signup was 2026-11-26.

### Competitor Quick Check

Firecrawl searches for SeatGeek, StubHub, and Vivid Seats product launches, pricing changes, and promotions in the last month did not surface a confirmed, authoritative competitor announcement worth acting on. Search results included third-party ticket-shopping and promo-code pages, but no verified major feature or pricing change. Raw search artifacts are in `.firecrawl/search-seatgeek-dec-2026.json`, `.firecrawl/search-stubhub-dec-2026.json`, and `.firecrawl/search-vividseats-dec-2026.json`.

### Feeder Notes

- **Content:** recent demand signals are concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup listings, but the sample is small and stale.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is wired in.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today's API totals; the necessary events are not being collected.
