## TicketScan Daily Dashboard — 2026-12-26

Measurement window: 2026-12-25 06:00 UTC through 2026-12-26 06:00 UTC. Database counts are from the deployed admin API. Visitor/page-view fields are unavailable because no GA/GTM reporting feed is connected to this agent.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | 0 | 0.29 | ↓ |
| Watchlist Items Added | 0 | 0 | 0.43 | ↓ |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 | 0 | 0.00 | → |
| Price Alerts Triggered | 0 | 0 | 0.00 | → |
| Drip Emails Sent | 0 | 0 | 0.00 | → |

The 7-day averages use the available first-party records for the seven preceding 24-hour windows. “N/A” means the platform exposes no trustworthy metric for that dimension, not zero activity.

### Totals

- Total registered users: **284**
- Total active watchlist items: **265**
- Total newsletter subscribers (active): **8**
- Total price-history records: **202**

### Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

UTM/source attribution is not available from the deployed admin API, and no UTM capture implementation was found in the frontend source.

### Top Pages (24h)

Not available. No page-view or bounce-rate report is connected to this workflow.

### Popular Events Being Saved to Watchlists

The API returned a tie at two saves per event. Top five returned rows:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saves
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 saves
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves

These are watchlist saves, not price-tracking activity.

### Competitor Quick Check

- SeatGeek’s Dec 16 product recap describes 2026 launches around partner analytics and operational intelligence; its newsroom also lists TourIQ, a predictive pricing-intelligence product launched in October. [SeatGeek 2026 product recap](https://seatgeek.com/blog/2026-product-releases), [SeatGeek newsroom](https://seatgeek.com/enterprise/newsroom)
- StubHub is facing public scrutiny over new dispute/arbitration terms scheduled for January 2027, with a Senate demand for answers by Dec 31. This is a buyer-protection/reputation issue, not a TicketScan product claim. [Senate Democratic Caucus statement](https://www.democrats.senate.gov/newsroom/press-releases/leader-schumer-blasts-stubhub-for-trying-to-price-fans-out-of-justice-demands-ticketing-giant-immediately-scrap-new-rules-that-make-wronged-consumers-pay-more)
- Vivid Seats’ official 2026 Holiday Giveaway is active through Jan 1, 2027; no material platform feature launch was found in this check. [Official rules](https://www.vividseats.com/holidaygiveaway2026)

### 🚨 Anomalies & Alerts

- **Tracking data gap:** Unique visitors, page views, bounce rate, traffic sources, UTM capture, and conversion counts are unavailable.
- **Conversion instrumentation gap:** GTM is present in the rendered HTML on sampled routes, but no explicit `dataLayer.push` or `gtag` calls were found for signup, watchlist add, comparison, or newsletter subscribe.
- **Price-data outage persists:** All 202 price-history records predate the current window; newest record is `2026-07-24T20:01:07Z`. Triggered alerts remain at 0. This is a data gap, not a live alert-success metric.
- **No first-party activity in current window:** 0 signups and 0 watchlist additions. The latest activity feed record is Dec 21, so this should be monitored but not overinterpreted.
- **Drip reporting gap:** `/api/admin/drip-stats` returned no sent-stat rows and 20 pending users; successful delivery cannot be verified from this feed.
- Admin endpoints responded successfully for stats, users, watchlist, newsletter, alerts, activity, popular-events, drip-stats, and price-history.

### Feed Notes for Other Agents

- Content/SEO: use watchlist-save demand only as a weak interest signal; there is no visitor or page-performance data today.
- Social/Paid/Email/CRO/Growth: do not infer channel performance or funnel conversion from this dashboard; instrumentation needs repair first.
- Product/status: do not make public claims about price tracking, price history, alerts, trends, or price-derived recommendations.
