## TicketScan Daily Dashboard — 2026-12-23

Data collection time: 2026-12-23, America/New_York. Admin API responses were live and successful unless noted below. The admin API does not expose Google Analytics visitor, page, source, bounce, comparison, or event-conversion aggregates, so those fields are marked unavailable rather than inferred.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29/day | → |
| Watchlist Items Added | 0 | 0 | 0.43/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00/day | → |
| Price Alerts Triggered | 0 | 0 | 0.00/day | → |
| Drip Emails Sent | 0 | 0 | 0.00/day | → |

The 7-day averages use Dec 16–22 inclusive and are calculated from the timestamped records returned by the admin endpoints. “Today” and “Yesterday” use UTC date buckets for consistency with the API timestamps.

### Totals

- Total registered users: **284**
- Total watchlist items: **265**
- Total active newsletter subscribers: **8**
- Total price history records: **202** (latest record: 2026-07-24 20:01 UTC)
- Triggered price alerts on record: **0**

### Traffic Sources (24h)

Unavailable. No GA/GTM reporting endpoint or export is connected to this agent. The admin API has no source/medium or UTM fields.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable. No pageview or bounce-rate data is exposed by the admin API, and the configured GTM container is not emitting the expected conversion events (see validation log).

### Popular Events Being Tracked

The endpoint returns an all-time list, not a 24-hour list. The top five returned event groups are:

1. Harry Styles: Together, Together — Madison Square Garden — 2 watchlist items
2. Harry Styles: Together, Together — Madison Square Garden — 2 watchlist items
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center — 2 watchlist items
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden — 2 watchlist items
5. Harry Styles: Together, Together — Madison Square Garden — 2 watchlist items

The endpoint returns several date-specific rows for the same event series, so these are not deduplicated artist/tour totals.

### Competitor Activity

- **SeatGeek:** Its Dec. 16, 2026 product roundup highlights conversational ticket discovery, personalized results with interactive maps and live listings, and the TourIQ predictive-pricing-intelligence launch from Oct. 2. This is relevant competitive pressure on discovery and personalization. [SeatGeek 2026 product roundup](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** New arbitration terms are drawing consumer-protection criticism and are reported to take effect Jan. 7, 2027. This is a trust/policy story, not a product feature to copy. [Senate Democratic Caucus release](https://www.democrats.senate.gov/newsroom/press-releases/leader-schumer-blasts-stubhub-for-trying-to-price-fans-out-of-justice-demands-ticketing-giant-immediately-scrap-new-rules-that-make-wronged-consumers-pay-more-and-wait-longer-to-fight-back)
- **Vivid Seats:** December coverage notes a $30-off/$400 promotion and 15% first-order offer via a third-party deals roundup; separately, the company disclosed a recapitalization agreement and a Nasdaq market-value compliance notice. Treat the coupon details as time-sensitive and third-party reported. [Forbes Vetted deals roundup](https://tollbit.forbes.com/sites/forbes-personal-shopper/article/vivid-seats-coupons/), [Vivid Seats investor release](https://vividseats.gcs-web.com/news-releases/news-release-details/vivid-seats-enters-transaction-support-agreement-comprehensive)

### 🚨 Anomalies & Alerts

- **Critical — conversion tracking is not validated:** GTM container `GTM-T476F9S4` is present on all seven tested deployed routes, but no `dataLayer.push` conversion calls were found in the deployed HTML or frontend source for signup, watchlist add, comparison, or newsletter subscribe. This means traffic may be visible in GTM while funnel events remain unmeasured.
- **High — registration route mismatch:** `/register` returns HTTP 200; `/signup` returns HTTP 404. Any campaign or CTA using `/signup` will lose registrations.
- **High — price data gap persists:** 202 price-history rows exist, but the newest is July 24, 2026. No current price-tracking, price-alert, or price-trend metric should be reported as active.
- **High — drip campaign appears inactive:** `/api/admin/drip-stats` returned an empty sent-stats array and 20 pending users, all with `last_email_sent: 0` in the returned sample.
- **Medium — popular-events report is stale for daily use:** the endpoint has no time filter and returns mostly historical 2026 events, so it cannot support a true 24-hour trend report.
- **Resolved/observed:** `/api/admin/alerts` returned HTTP 200 with an empty list today; there are no triggered alerts on record.

### Recommended handoff

1. Add explicit `dataLayer.push` calls for `signup`, `watchlist_add`, `comparison_run`, `newsletter_subscribe`, and outbound seller clicks, then verify them in GTM Preview.
2. Redirect or alias `/signup` to `/register`, and audit campaign links for the broken route.
3. Repair the drip sender and remove/replace stale price-alert promises from email templates while price tracking is down.
4. Add date-window parameters to admin activity/popular-event reporting, or connect a GA4 export for visitor, page, source, and bounce metrics.
