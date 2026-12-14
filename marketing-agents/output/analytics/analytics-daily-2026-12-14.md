## TicketScan Daily Dashboard — 2026-12-14

Internal report. Data pulled from the deployed admin API at 2026-12-14 11:00 UTC. Activity windows are UTC: today is 2026-12-13 11:00–2026-12-14 11:00; yesterday is 2026-12-12 11:00–2026-12-13 11:00; the seven-day baseline is 2026-12-07 11:00–2026-12-14 11:00.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29 | → |
| Watchlist Items Added | 0 | 0 | 0.14 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

The API does not expose visitor, pageview, comparison-event, bounce-rate, UTM, or daily historical aggregates. Seven-day averages above are exact available counts divided by seven: 2 signups and 1 watchlist addition. Drip stats returned no sent rows and 20 pending users.

### Totals

- Total registered users: **282**
- Total current watchlist items: **262**
- Total active newsletter subscribers: **8**
- Total price-history records: **202**

Price history is historical only: the newest record is **2026-07-24 20:01 UTC**. It is not current pricing data and must not be used in marketing claims.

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

The five highest rows from `/api/admin/popular-events` are tied at two watchlist rows each. Repeated names are separate event IDs/dates, not unique users.

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

- GTM container **passes** on `/`, `/register`, `/dashboard`, `/compare`, `/venues`, and `/watchlist`; live HTML contains `GTM-T476F9S4`.
- `/onsale` **fails** availability: deployed route returns HTTP 404. The 404 HTML still contains the shared GTM snippet.
- Signup, watchlist-add, price-comparison, and newsletter-subscribe events remain **fail / unverified**: no explicit `dataLayer.push`, `window.dataLayer`, or `gtag()` calls were found in `web/src`.
- UTM capture/persistence remains **not found**.

Full log: [tracking-validation-2026-12-14.md](tracking-validation-2026-12-14.md).

### Competitor Quick Check

- **SeatGeek:** Its official newsroom shows no December product launch; the newest visible update is an official partnership dated November 6, while the latest major product release shown is TourIQ from October 2. [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom)
- **StubHub:** The newest visible December newsroom item is a December 3 New Year’s Eve event-planning article, not a product launch or broad promotion. No notable December consumer promotion surfaced in the official newsroom. [StubHub newsroom](https://newsroom.stubhub.com/) · [December 3 article](https://newsroom.stubhub.com/2026/12/03/new-years-eve-event-planning-why-it-pays-to-start-your-search-early/)
- **Vivid Seats:** The notable current item is corporate, not product activity: a December 11 SEC filing reporting Nasdaq market-value non-compliance and a compliance period through June 7, 2027. [SEC filing](https://investors.vividseats.com/static-files/31ae1ef4-3fc8-491c-b46f-8a1b4645de87)

### 🚨 Anomalies & Alerts

- **Route regression:** `/onsale` returned 404 in the live spot-check. Restore it or remove it from campaign links.
- **Telemetry gap:** Unique visitors, pageviews, bounce rate, traffic sources, comparisons, conversions, and UTM dimensions remain unavailable.
- **Conversion instrumentation gap:** GTM loads on available pages, but the four requested conversion events are not explicitly pushed from the frontend.
- **Low activity:** No signups, watchlist additions, or newsletter subscriptions in the last 24 hours. The seven-day baseline is tiny: 2 signups and 1 watchlist addition.
- **Price-tracking outage persists:** 202 historical records remain, newest record 2026-07-24; 0 alerts are recorded. Do not use price intelligence in marketing copy.
- **Drip campaign idle:** 0 sends are recorded; the endpoint returned 20 pending users, including users beyond the campaign’s 30-day schedule. Verify cron and SMTP delivery.

### Feeder Notes

- **Content / Social:** interest is concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup events; each top row represents only two watchlist rows.
- **SEO / Paid / CRO / Growth:** do not infer channel performance or funnel conversion from today’s API totals.
- **Engineering priority:** restore `/onsale`, add typed conversion-event pushes, persist UTM parameters, expose daily aggregates, and verify drip execution.

