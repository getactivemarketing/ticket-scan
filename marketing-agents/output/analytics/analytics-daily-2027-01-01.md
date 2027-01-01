## TicketScan Daily Dashboard — 2027-01-01

Run window: 2026-12-31 06:00 UTC–2027-01-01 06:00 UTC. Live admin API snapshot taken 2027-01-01. GA/GTM visitor and page-level reporting was not available to this run.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 1 | 0.14/day | ↓ |
| Watchlist Items Added | 0 | 0 | 0/day | → |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0/day | → |
| Price Alerts Triggered | 0 | 0 | 0/day | → |
| Drip Emails Sent | 0 recorded | 0 recorded | N/A | — |

Notes: “Today” and “Yesterday” use UTC calendar dates for consistency with the 06:00 UTC agent schedule. Signup/watchlist/newsletter counts were calculated from the complete records returned by the admin endpoints. The API exposes no visitor, pageview, comparison-event, or historical drip aggregate suitable for the remaining cells.

### Totals

- Total registered users: **285**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price history records returned: **202**

The latest price-history record is timestamped **2026-07-24 20:01 UTC**. Price tracking remains down; these records are historical and are not used for public claims.

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No GA4 export or traffic-source endpoint is available in this run environment. UTM capture is therefore unverified.

### Top Pages (24h)

Unavailable: no pageview/bounce-rate dataset was exposed to the agent. The deployed homepage, dashboard, compare, register, and watchlist routes all returned HTTP 200 during the spot-check.

### Popular Events Being Tracked

Top five event records from `/api/admin/popular-events` (watch count):

1. Harry Styles: Together, Together — Madison Square Garden — **2** watches
2. Harry Styles: Together, Together — Madison Square Garden — **2** watches
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center — **2** watches
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden — **2** watches
5. Harry Styles: Together, Together — Madison Square Garden — **2** watches

The endpoint returns event records rather than a normalized artist/event rollup, so repeated tour names on different dates are shown separately.

### 🚨 Anomalies & Alerts

- **Tracking gap:** GTM is present, but no explicit client-side `dataLayer.push` or equivalent event calls were found for signup, watchlist add, comparison, or newsletter subscription. See [tracking validation log](./analytics-tracking-validation-2027-01-01.md).
- **Price-data gap:** the price-history endpoint has no records after 2026-07-24; triggered alerts are **0** and the product-status outage remains active.
- **Drip gap:** `/api/admin/drip-stats` reports no sent-email aggregate rows and 20 pending users, including users beyond the 30-day schedule threshold. This suggests drip execution or logging needs investigation.
- **Low activity:** one signup occurred in the prior UTC calendar day; no signups, watchlist adds, newsletter subscriptions, or alerts occurred in the current 24-hour window.

### Competitor Quick Check

- **SeatGeek:** its 2026 product recap highlights agentic search, Spotify and ChatGPT integrations; it also launched TourIQ for promoter/venue predictive pricing. This is a meaningful discovery and supply-side intelligence push. [SeatGeek 2026 product releases](https://seatgeek.com/blog/2026-product-releases), [TourIQ announcement](https://seatgeek.com/press/SeatGeek%20Launches%20TourIQ)
- **StubHub:** revised arbitration terms are reported as scheduled for January 8, 2027, including a more burdensome dispute process. Separately, the FTC announced a $10 million settlement over fee-disclosure practices in 2026. This is a consumer-protection watch item, not a product win. [TicketNews report](https://www.ticketnews.com/2026/12/schumer-stubhub-arbitration/), [FTC settlement](https://www.ftc.gov/news-events/news/press-releases/2026/04/stubhub-refunding-10-million-fees-consumers-after-deceptive-ticket-pricing)
- **Vivid Seats:** the latest notable corporate development found was a recapitalization transaction support agreement, rather than a new consumer feature. [Vivid Seats investor release](https://investors.vividseats.com/node/11411/pdf)

### Agent Handoff

- Content: use venue/onsale facts and general fee-checking advice; do not reference TicketScan price trends or alerts.
- SEO: traffic and landing-page performance are unavailable from this run; do not treat zero API activity as zero organic traffic.
- Social/paid/email/CRO/growth: visitor, attribution, funnel, and retention metrics are unavailable until analytics access and event instrumentation are fixed.
