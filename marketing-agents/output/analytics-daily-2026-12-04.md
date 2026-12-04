## TicketScan Daily Dashboard — 2026-12-04

Snapshot taken 2026-12-04 06:00 EST / 11:00 UTC. Live API endpoints returned HTTP 200 with the admin key.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 1 | 0.14 | ↓ |
| Watchlist Items Added | 0 | 0 | 0 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0 | → |
| Price Alerts Triggered | 0 | 0 | 0 | → |
| Drip Emails Sent | 0* | 0* | 0* | → |

`N/A` means the current admin API does not expose that metric. The averages use observed backend records in the rolling seven-day window ending at 2026-12-04 11:00 UTC. *Drip stats returned an empty `stats` array; treat this as no recorded sends, not proof that SMTP delivery has been independently verified.*

### Totals

- Total registered users: **279**
- Total active watchlist items: **261** rows (the API labels these watchlist items; they are not price-tracked events)
- Total newsletter subscribers (active): **8**
- Total price history records: **50**

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

The admin API has no visitor, referrer, UTM, or source-attribution data endpoint. GTM is present, but no custom conversion pushes were found in the application source.

### Top Pages (24h)

Unavailable. No page-view or bounce-rate data is exposed by the current API, and no GA4 reporting credential is configured for this run.

### Popular Events Being Tracked

The popular-events endpoint returned a ten-way tie at `watch_count: 2`; the first five returned were:

1. Harry Styles: Together, Together — Madison Square Garden, New York
2. Harry Styles: Together, Together — Madison Square Garden, New York
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York
5. Harry Styles: Together, Together — Madison Square Garden, New York

These are watchlist counts, not price-tracking counts.

### Tracking Validation

- **GTM loading:** PASS on sampled `/`, `/dashboard`, and `/watchlist` HTML. Container: `GTM-T476F9S4`.
- **Signup event:** FAIL / not implemented. No custom `dataLayer.push` was found; backend signup activity exists.
- **Watchlist-add event:** FAIL / not implemented. No custom `dataLayer.push` was found; backend watchlist activity exists.
- **Price-comparison event:** FAIL / not implemented, and the product status says price comparison is currently unavailable.
- **Newsletter-subscribe event:** FAIL / not implemented. Backend subscriptions exist, but no analytics event was found.
- **UTM capture:** NOT VERIFIABLE. No source/UTM reporting is exposed by the admin API.
- **New pages missing tracking:** No sampled page was missing the GTM container. Event-level tracking remains missing globally.

### 🚨 Anomalies & Alerts

- **Critical data gap:** the newest price-history record is `2026-07-24T20:01:07Z`; there are no records after July 24. Price history, price trends, price comparisons, buy/wait calls, and price-drop alerts must remain excluded from public claims.
- **Zero alerts:** `/api/admin/alerts` returned HTTP 200 today with zero rows, correcting the older handoff note that described this endpoint as HTTP 500. This does not indicate that alerting is healthy; the underlying price feed remains empty.
- **Drip gap:** `/api/admin/drip-stats` returned an empty stats array while listing pending users, including users well beyond the scheduled send windows. Investigate cron/SMTP delivery before claiming the drip campaign is sending.
- **Analytics gap:** GTM loads but custom conversion events are absent, so visitor, funnel, page, referrer, UTM, and bounce metrics cannot be trusted or reported.
- **Growth concentration:** only one signup appears in the rolling seven-day window; no watchlist additions or newsletter subscriptions appear in the last seven days.

### Competitor Quick Check

- **SeatGeek:** its newsroom lists the TourIQ predictive pricing product (October 2, 2026) and the Ask SeatGeek conversational search launch (August 26, 2026), plus a new Chief Business Officer announced November 5. These are notable product and growth moves, not a confirmed consumer price promotion. Sources: [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom), [Ask SeatGeek](https://seatgeek.com/press/seatgeek-launches-ask-seatgeek-bringing-conversational-ai-search-to-its-marketplace).
- **StubHub:** its investor release reports Q3 2026 results on November 10, including increased full-year GMS outlook; no current consumer promotion or pricing change was confirmed in this check. Source: [StubHub Q3 2026 results](https://investors.stubhub.com/news/news-details/2026/StubHub-Announces-Third-Quarter-2026-Results/default.aspx).
- **Vivid Seats:** reported Q3 2026 results in November and announced a comprehensive recapitalization transaction-support agreement on November 19. This is significant company news, not evidence of a user-facing promotion. Sources: [Q3 results](https://investors.vividseats.com/news-releases/news-release-details/vivid-seats-reports-third-quarter-2026-results), [recapitalization announcement](https://investors.vividseats.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive).

### Agent Feed Notes

- **Content:** use venue/onsale facts and the tied popular-event list; do not cite price history or “our data shows” pricing claims.
- **SEO:** traffic and landing-page performance are unavailable until analytics reporting is connected.
- **Social/Paid:** no visitor or conversion attribution is available; do not calculate ROAS or channel conversion rates from this dashboard.
- **Email:** 8 active subscribers; drip delivery is unverified and appears to have no recorded sends.
- **CRO/Growth:** funnel and retention analysis are blocked by missing custom events; backend signups/watchlist rows are the only reliable activity signals today.
