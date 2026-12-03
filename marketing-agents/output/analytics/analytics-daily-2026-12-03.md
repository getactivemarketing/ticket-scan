# TicketScan Daily Dashboard — 2026-12-03

**Run:** 2026-12-03 00:35 EST / 05:35 UTC  
**Data sources:** deployed admin API, homepage source check, competitor-news search  
**Important:** Analytics admin endpoints do not expose visitor, pageview, channel, comparison, bounce-rate, or historical daily aggregates. Those cells are marked `N/A` rather than estimated.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 1 | 0 observed | N/A | ↑ |
| Watchlist Items Added | 0 observed | 0 observed | N/A | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | N/A | → |
| Price Alerts Triggered | 0 | 0 | N/A | → |
| Drip Emails Sent | 0 | 0 | N/A | → |

`New signups today` and `usersThisWeek` are reported by `/api/admin/stats`. The activity feed confirms one signup on December 3; its visible recent window contains no December 2 activity. Watchlist and newsletter “today” values are based on the visible activity feed and current subscriber records.

## Totals

- Total registered users: **279**
- Total active watchlist items: **261**
- Total active newsletter subscribers: **8**
- Total price-history records: **Not exposed**; `/api/admin/price-history` returns a 50-row page, with the latest row at **2026-07-24 20:01 UTC**.

## Traffic Sources (24h)

Not available from the admin API. No source, UTM, visitor, or signup-attribution fields are exposed.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

## Top Pages (24h)

Not available. No pageview or bounce-rate telemetry is exposed by the admin API.

## Popular Events Being Watched

The endpoint returns event-level rows, not a deduplicated performer rollup. The top five returned rows are tied at two watchlist records each:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2

## 🚨 Anomalies & Alerts

- **Critical data gap:** Price history remains stale; latest recorded row is July 24. Price alerts are zero, consistent with the known tracking outage. Do not use this as evidence of low demand.
- **Tracking failure:** GTM container `GTM-T476F9S4` is present on the homepage, but no explicit `dataLayer.push`, `gtag`, or typed conversion event was found for signup, watchlist add, comparison, or newsletter subscription. See [tracking-validation-2026-12-03.md](tracking-validation-2026-12-03.md).
- **Email gap:** Drip stats returns zero sent rows and 20 pending users, including users past scheduled day thresholds. Delivery, opens, clicks, and bounces are not exposed.
- **Alert endpoint:** `/api/admin/alerts` returned HTTP 200 with an empty result today, despite the older handoff noting a 500. This appears improved, but no alert records exist to validate end-to-end behavior.
- **Data freshness:** The visible activity feed has 20 recent rows and reaches back to October 1; it is not sufficient for a reliable 7-day average.

## Competitor Quick Check

No material, confirmed SeatGeek, StubHub, or Vivid Seats product launch was found in the last-month news search. Results were mostly ticket-buying/editorial pages; one Vivid Seats promotion-code result appeared, but it was not an official announcement and is not treated as verified competitor activity. Search evidence is retained in `.firecrawl/`.

## Agent Handoff

- **Content / SEO:** Use the current demand signal cautiously: Harry Styles, Ariana Grande, NBA, and World Cup-related rows are present, but the feed is small and tied.
- **Social / Paid:** No channel or conversion attribution is available; do not report campaign ROI from this dashboard.
- **Email:** Treat drip delivery as unverified; the API reports zero sends.
- **CRO / Growth:** The immediate priority is event instrumentation and UTM persistence, not optimization based on missing funnel data.
