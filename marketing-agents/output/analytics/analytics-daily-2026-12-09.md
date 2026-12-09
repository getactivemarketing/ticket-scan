## TicketScan Daily Dashboard — 2026-12-09

Internal report. Live admin API data was pulled on 2026-12-09. Activity windows are UTC. The API does not expose visitor, pageview, bounce-rate, comparison-event, UTM, or daily historical aggregates for most metrics.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.43 | ↓ |
| Watchlist Items Added | 0 | 0 | 0 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

Notes: three signups occurred in the rolling seven-day window, so the displayed average is 3 ÷ 7. No watchlist or newsletter additions were present in the activity feed during that window. Drip stats returned no sends.

### Totals

- Total registered users: **281**
- Total current watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total price-history records: **202** (latest record: 2026-07-24 20:01 UTC)

The price-history total is historical only. It is not current pricing data and must not be used in public marketing claims.

### Traffic Sources (24h)

Unavailable: no visitor/source export, UTM persistence, or daily attribution endpoint is connected.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable: pageviews and bounce rate are not exposed by the connected analytics or admin API.

### Popular Events Being Watched

Top five rows from `/api/admin/popular-events`; each has two watchlist rows. These are historical event dates, not a current popularity ranking:

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

See [tracking-validation-2026-12-09.md](tracking-validation-2026-12-09.md).

- GTM container present on all six sampled live routes.
- Signup, watchlist-add, comparison, and newsletter conversion events remain unverified/not implemented in source.
- UTM capture and persistence were not found.

### Competitor Quick Check

- SeatGeek's newsroom lists TourIQ, a predictive pricing-intelligence product launched October 2, 2026, and Ask SeatGeek, a conversational search product launched August 26, 2026. These are notable positioning signals, not a same-day promotion.
- StubHub announced Distribution Manager, an AI-powered self-serve tool for artists, teams, and venues, on March 18, 2026.
- No verified same-day SeatGeek or StubHub pricing change surfaced. Vivid Seats promotional search results were coupon-heavy and not reliable enough to treat as an official current offer.

### 🚨 Anomalies & Alerts

- **Telemetry gap:** visitors, pageviews, bounce rate, traffic sources, comparisons, and conversion rates remain unavailable.
- **Conversion instrumentation gap:** GTM loads, but explicit conversion events are still absent. This is the highest-priority analytics defect.
- **Zero recent activity:** no signup, watchlist, or newsletter activity in the latest 24-hour window; three signups occurred in the last seven days.
- **Price-tracking outage persists:** 202 historical records remain, newest record 2026-07-24; zero alerts are recorded. Do not use price intelligence in marketing claims.
- **Drip campaign idle:** stats returned zero sends and pending users remain in the queue, including users older than the campaign thresholds. Verify cron and SMTP delivery.

### Feeder Notes

- Content: current admin signals are too stale and sparse to support a current demand story; use verified event availability, onsale dates, and venue-guide facts instead.
- SEO: organic landing-page performance is unavailable until analytics export/access is connected.
- Social / Paid / Email / CRO / Growth: do not infer channel performance or funnel conversion from today's totals.
- Engineering: add typed `dataLayer.push` events, persist UTM parameters, expose daily aggregates, fix `/api/admin/alerts` if it regresses, and verify drip execution.
