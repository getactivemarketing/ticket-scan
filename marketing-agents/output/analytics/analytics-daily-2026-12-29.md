# TicketScan Daily Dashboard — 2026-12-29

Run completed 2026-12-29 at 06:01 EST / 11:01 UTC. The 24-hour window is rolling, from 2026-12-28 11:01 UTC through 2026-12-29 11:01 UTC. No public copy was created or posted.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A — not instrumented | N/A | N/A | — |
| New Signups | 0 | 0 | 0.0 | → |
| Watchlist Items Added | 0 | 0 | 0.0 | → |
| Price Comparisons Run | N/A — no event telemetry | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.0 | → |
| Price Alerts Triggered | 0 | 0 | 0.0 | → |
| Drip Emails Sent | 0 | 0 | 0.0 | → |

“Yesterday” and the 7-day average are based on the same rolling database fields where available. Visitor, comparison, and source metrics cannot be calculated because the site does not emit those events and the admin API has no traffic report.

## Totals

- Total registered users: **284**
- Total saved watchlist rows: **265** (these are saved events, not active price tracking)
- Total active newsletter subscribers: **8**
- Total price-history records: **202**, with the newest record at **2026-07-24 20:01 UTC**
- Active target-price alerts: **0**
- Triggered alerts returned by admin API: **0**

## Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No UTM capture or source-attribution field was found in the frontend code or admin API response.

## Top Pages (24h)

Unavailable. There is no pageview/top-page report exposed by the admin API. GTM is present on the sampled routes, but no pageview or route event was observable in the HTML data layer beyond the GTM bootstrap.

## Popular Events Being Tracked

The `/api/admin/popular-events` endpoint returned historical saved-event rows rather than a current 24-hour trend. The top five endpoint results were all at `watch_count: 2`:

1. Harry Styles: Together, Together — Madison Square Garden, New York — event date 2026-09-04
2. Harry Styles: Together, Together — Madison Square Garden, New York — event date 2026-08-28
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — event date 2026-07-13
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — event date 2026-06-16
5. Harry Styles: Together, Together — Madison Square Garden, New York — event date 2026-08-29

Treat this list as an endpoint sanity check, not current demand data.

## Tracking Validation

- **GTM loading:** PASS in source and live HTML on `/`, `/dashboard`, `/compare`, `/register`, `/watchlist`, `/onsales`, and `/venues/metlife-stadium`; all seven returned HTTP 200 and contained container `GTM-T476F9S4`.
- **Signup event:** FAIL / not implemented. Registration calls the auth API but no `dataLayer.push` or named analytics event was found.
- **Watchlist-add event:** FAIL / not implemented. The UI calls `api.addToWatchlist`, but no analytics event is emitted.
- **Price-comparison event:** FAIL / not implemented. The compare flow has no observable analytics event; price-comparison product data is also currently unavailable.
- **Newsletter-subscribe event:** FAIL / not implemented. The form posts to the newsletter API but does not push an analytics event.
- **Outbound seller click:** FAIL / not implemented. Seller links are present, but no outbound-click event was found.
- **UTM capture:** FAIL / not found. No UTM parsing or persistence was found in the frontend source or admin API.
- **Analytics skill:** `analytics-tracking` is not installed in this workspace. This validation used a manual source/live-page equivalent; see the separate validation log.

## Competitor Activity

- **SeatGeek:** its December 16 product recap says it brought ticket discovery into ChatGPT and launched/expanded AI-oriented discovery and predictive intelligence products, including TourIQ. This is the clearest notable product movement in the scan: conversational discovery and AI-assisted ticket intelligence are becoming table stakes. [SeatGeek — A year of what’s next](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** a December 2026 report says new dispute/arbitration terms are drawing consumer-protection scrutiny ahead of January 8, 2027. This is a trust/friction story, not a product feature to imitate. [Music Business Worldwide — StubHub arbitration terms](https://www.musicbusinessworldwide.com/news/chuck-schumer-warns-stubhub-hell-call-the-ftc-unless-it-drops-new-arbitration-terms/)
- **Vivid Seats:** the company is running a 2026 holiday giveaway through January 1, 2027, and recently announced a lender-backed recapitalization process. The giveaway is the relevant consumer promotion; the financing news is a business-risk signal, not a marketing tactic. [Vivid Seats — Holiday Giveaway rules](https://www.vividseats.com/holidaygiveaway2026), [Vivid Seats — Q3 2026 results](https://investors.vividseats.com/news-releases/news-release-details/vivid-seats-reports-third-quarter-2026-results)

## 🚨 Anomalies & Alerts

1. **Measurement gap — high priority:** all requested visitor, traffic-source, top-page, bounce-rate, comparison, and conversion metrics are unavailable. GTM loads, but the application emits no named conversion events or UTM data.
2. **Price-data gap — high priority:** the newest of 202 price-history records is from July 24, 2026. Do not use price-history, alert, or buy-timing claims in public copy.
3. **Drip delivery gap — high priority:** `/api/admin/drip-stats` reports 20 pending users and zero sent records; every sampled pending user has `last_email_sent: 0`. Do not manually trigger the drip runner without an explicit send decision.
4. **No recent product activity in exposed logs:** the newest activity record is a watchlist save on December 21, 2026. This is a data observation, not proof that the site had no traffic; anonymous visits and most frontend actions are not recorded.
5. **Alert endpoint status:** `/api/admin/alerts?limit=10000` returned HTTP 200 with an empty result in this run. The handoff’s older HTTP 500 issue was not reproduced today, but the empty result is consistent with the price-tracking outage.

## Handoffs

- **SEO:** organic traffic, landing-page visits, and search conversions cannot be evaluated until pageview/source events or Search Console exports are connected.
- **Content/Social:** use only verified event, venue, onsale/presale, and general ticket-buying guidance; do not cite TicketScan price data or alerts.
- **Paid Ads:** pause optimization on conversion claims until signup, watchlist, seller-click, and UTM events are implemented and verified.
- **Email:** investigate the zero-send drip state before any backlog send; current product-status restrictions still apply.
- **CRO/Engineering:** instrument `search_started`, `event_opened`, `seller_click`, `venue_guide_opened`, `onsale_opened`, `watchlist_added`, `signup_completed`, and `newsletter_subscribed`, with route family and UTM source where consent permits.

## Sources Checked

- Deployed admin API: `/stats`, `/users?limit=10000`, `/watchlist?limit=10000`, `/newsletter?limit=10000`, `/alerts?limit=10000`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history?limit=10000`.
- Frontend source: `web/src/app/layout.tsx`, `web/src/components/EventCard.tsx`, `web/src/components/NewsletterSignup.tsx`, `web/src/context/AuthContext.tsx`, and API call sites.
- Live routes: seven-route GTM/HTTP spot check.
