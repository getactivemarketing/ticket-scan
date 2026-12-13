## TicketScan Daily Dashboard — 2026-12-13

Internal report. Data pulled from the deployed admin API on 2026-12-13 at 11:00 UTC. Activity windows are UTC: today is 2026-12-12 11:00–2026-12-13 11:00; yesterday is 2026-12-11 11:00–2026-12-12 11:00; seven-day window is 2026-12-06 11:00–2026-12-13 11:00.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.43 | → |
| Watchlist Items Added | 0 | 0 | 0.14 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0 | 0 | 0 | → |

The API exposes current totals and user records, but no visitor, pageview, comparison-event, bounce-rate, or daily historical aggregate data. Seven-day averages above are exact counts divided by seven for signups, watchlist additions, and newsletters. Drip stats has no sent rows; its pending-user response is capped at 20.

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

The top five rows from `/api/admin/popular-events` each have two watchlist rows. Repeated names are separate event IDs/dates, not unique users.

1. Harry Styles: Together, Together — Madison Square Garden, New York (2026-09-04)
2. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-28)
3. Ariana Grande — The Eternal Sunshine Tour — Barclays Center, Brooklyn (2026-07-13)
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York (2026-06-16)
5. Harry Styles: Together, Together — Madison Square Garden, New York (2026-08-29)

### Tracking Validation

- GTM container: **PASS** on `/`, `/register`, `/dashboard`, `/compare`, `/venues`, and `/watchlist`; live HTML contains `GTM-T476F9S4`.
- `/onsale`: **FAIL** — deployed route returned HTTP 404. The 404 HTML still contains the shared GTM snippet, but that does not make the page available.
- Signup, watchlist-add, price-comparison, and newsletter-subscribe events: **FAIL / unverified** — no explicit `dataLayer.push`, `window.dataLayer`, or `gtag()` calls found in `web/src`.
- UTM capture: **FAIL / not found** — no `utm_` capture or persistence implementation found in `web/src`.

Full validation log: [tracking-validation-2026-12-13.md](tracking-validation-2026-12-13.md).

### Competitor Quick Check

- **SeatGeek:** Its official newsroom’s newest listed product release remains TourIQ, launched October 2, 2026; no newer December product launch surfaced. Its promo-code page currently advertises `SEATGEEK10`, while its offers page says no offers are available, so treat the promotion as unverified at checkout. [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom) · [promo-code page](https://seatgeek.com/promo-code) · [offers page](https://seatgeek.com/seatgeek-tickets/offers)
- **StubHub:** No December product launch or broad promotion surfaced in the official newsroom. The latest visible promotion found was the Paze offer announced October 19 and stated to run through November 15, 2026, so it is expired. [StubHub newsroom](https://newsroom.stubhub.com/) · [Paze promotion](https://newsroom.stubhub.com/2026/10/19/stubhub-paze-promotion-20-off/)
- **Vivid Seats:** The notable December item is an SEC filing dated December 11 concerning Nasdaq market-value non-compliance, not a consumer feature or promotion. [Vivid Seats SEC filing](https://investors.vividseats.com/static-files/31ae1ef4-3fc8-491c-b46f-8a1b4645de87)

### 🚨 Anomalies & Alerts

- **Route regression:** `/onsale` returned 404 in the live spot-check. Investigate before using onsale pages in campaigns.
- **Telemetry gap:** Unique visitors, pageviews, bounce rate, traffic sources, comparisons, and conversion rates remain unavailable.
- **Conversion instrumentation gap:** GTM loads on available pages, but signup, watchlist, comparison, and newsletter events are not explicitly sent.
- **Low activity:** No signups, watchlist additions, or newsletter subscriptions in the last 24 hours. The seven-day baseline is tiny: 3 signups and 1 watchlist addition.
- **Price-tracking outage persists:** 202 historical records remain, newest record 2026-07-24; 0 alerts are recorded. Do not use price intelligence in marketing copy.
- **Drip campaign idle:** 0 sends are recorded. The endpoint returns 20 pending users, including users more than 30 days from signup; verify cron and SMTP delivery.

### Feeder Notes

- **Content:** watchlist interest is concentrated in Harry Styles, Ariana Grande, NBA Finals inventory, and World Cup events; each top row represents only two watchlist rows.
- **SEO:** organic landing-page performance is unavailable until analytics export/access is connected.
- **Social / Paid / Email / CRO / Growth:** do not infer channel performance or funnel conversion from today’s API totals.
- **Engineering priority:** restore `/onsale`, add typed `dataLayer.push` events, persist UTM parameters, expose daily aggregates, and verify drip execution.
