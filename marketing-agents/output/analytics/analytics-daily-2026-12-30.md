# TicketScan Daily Dashboard — 2026-12-30

Run completed 2026-12-30. Measurement window: 2026-12-29 00:00–2026-12-30 00:00 UTC. Visitor, pageview, bounce-rate, source, and comparison-run metrics are not exposed by the current analytics/admin surface, so they are marked N/A rather than estimated.

## Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.0 | → |
| Watchlist Items Added | 0 | 0 | 0.0 | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.0 | → |
| Price Alerts Triggered | 0 | 0 | 0.0 | → |
| Drip Emails Sent | 0 recorded | 0 recorded | 0.0 recorded | → |

The durable activity feed has no signup, watchlist, or newsletter activity in the window. “Watchlist items” means saved events; it does not mean events with working price tracking.

## Totals

- Total registered users: **284**
- Total saved watchlist rows: **265**
- Total active newsletter subscribers: **8**
- Total price-history records: **202**; newest record: **2026-07-24 20:01 UTC**
- Active alerts: **0**
- Triggered alerts returned: **0**

## Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No referrer, UTM, visitor, or source-attributed signup fields are available.

## Top Pages (24h)

Unavailable. The admin API has no pageview or bounce-rate report, and GTM loading alone does not provide page-level analytics to this agent.

## Popular Events Being Saved

The popular-events endpoint returns historical saved-event rows, not a 24-hour demand report. The top five returned rows were tied at two saves:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-09-04
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-08-28
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2026-07-13
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2026-06-16
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2026-08-29

## Competitor Quick Check

- **SeatGeek:** Its Dec. 16 product recap highlights conversational AI search (“Ask SeatGeek”) and TourIQ predictive intelligence for promoters. This is the clearest current competitive product signal: natural-language discovery and ticket intelligence are becoming table stakes. [SeatGeek — A year of what’s next](https://seatgeek.com/blog/2026-product-releases)
- **StubHub:** Its Dec. 16 user-agreement update covers postponed events, delivery deadlines, dispute resolution, and arbitration. This is a trust/friction item, not a feature to mirror. [StubHub — User Agreement update](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/)
- **Vivid Seats:** Its official 2026 Holiday Giveaway runs through Jan. 1, 2027 and awards a $1,000 gift card. [Vivid Seats — 2026 Holiday Giveaway](https://www.vividseats.com/holidaygiveaway2026)

## 🚨 Anomalies & Alerts

1. **High-priority measurement gap:** visitor, pageview, bounce-rate, traffic-source, UTM, and comparison-run metrics remain unavailable.
2. **Conversion tracking gap:** GTM loads on sampled routes, but no explicit signup, watchlist-add, comparison, or newsletter-subscribe events were found. See `analytics-tracking-validation-2026-12-30.md`.
3. **Price-data gap:** the newest of 202 price-history records is from July 24, and no alerts fired. Do not use TicketScan price-history, alert, trend, or buy-timing claims in public copy.
4. **Drip delivery gap:** `/api/admin/drip-stats` returned no sent-stat rows and pending users with `last_email_sent: 0`. Do not manually trigger the campaign without an explicit send decision.
5. **Low recent product activity:** the newest exposed activity record is a Dec. 21 watchlist save. This does not measure anonymous traffic.

## Handoffs

- **Content/Social:** use only verified event, venue, onsale/presale, seller-link, and general ticket-buying guidance. Do not cite TicketScan price data or alerts.
- **SEO/Paid Ads/CRO:** do not optimize against visitor, source, bounce, or conversion numbers until telemetry is implemented and exported.
- **Email:** investigate the zero-send drip state before sending any backlog.
- **Engineering:** instrument `search_started`, `event_opened`, `seller_click`, `venue_guide_opened`, `onsale_opened`, `watchlist_added`, `signup_completed`, and `newsletter_subscribed`, with consent-aware UTM persistence.

## Sources Checked

- Live admin API: `/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`.
- Frontend source: `web/src/app/layout.tsx`, `web/src/components/NewsletterSignup.tsx`, `web/src/components/EventCard.tsx`, auth, compare, and API call sites.
- Production HTML: `/`, `/dashboard`, `/compare`, `/register`, `/watchlist`, `/onsales`, `/venues/metlife-stadium`.
