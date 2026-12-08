## TicketScan Daily Dashboard — 2026-12-08

**Run status: blocked for live platform metrics.** The deployed admin API was reachable, but all nine requested admin endpoints returned HTTP 401 `Unauthorized` with the documented admin key. Therefore no Dec 8 activity totals, daily comparisons, or anomaly calculations are claimed here.

The last successful snapshot is included only for continuity; it is **not** today’s data.

### Key Metrics (24h)

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A — no analytics export | N/A | N/A | — |
| New Signups | N/A — admin API unauthorized | N/A | N/A | — |
| Watchlist Items Added | N/A — admin API unauthorized | N/A | N/A | — |
| Price Comparisons Run | N/A — no queryable event metric | N/A | N/A | — |
| Newsletter Subscribers | N/A — admin API unauthorized | N/A | N/A | — |
| Price Alerts Triggered | N/A — admin API unauthorized; feature is down | N/A | N/A | — |
| Drip Emails Sent | N/A — admin API unauthorized | N/A | N/A | — |

### Last Successful Snapshot — 2026-12-07

- Registered users: **280**
- Saved watchlist rows: **261**; these are saved events, not events being price-tracked
- Active newsletter subscribers: **8**
- Price-history rows: **202**, newest row **2026-07-24 20:01 UTC**
- Reported triggered alerts: **0**; price tracking remains down
- Reported drip sends: **0**, with **20 pending users** in the last successful response

### Traffic Sources (24h)

Unavailable. The admin API does not expose source, UTM, visitor, or signup-attribution data, and the live admin API is currently unauthorized.

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

### Top Pages (24h)

Unavailable. No pageview or bounce-rate report is exposed by the current integration.

### Popular Events Being Saved

Unavailable for Dec 8 because `/api/admin/popular-events` returned 401. The Dec 7 snapshot showed a tie at two saved rows across Harry Styles, Ariana Grande, NBA Finals inventory, a World Cup match, and Noah Kahan. This is a directional saved-event signal only, not price or visitor data.

### Competitor Quick Check

- **SeatGeek:** Its official newsroom lists TourIQ, a predictive pricing-intelligence product launched October 2, plus November leadership and partnership updates. This is a meaningful product/enterprise signal, not a TicketScan price-data claim. https://seatgeek.com/enterprise/newsroom
- **StubHub:** Its official newsroom has a December 3, 2026 “Screens to Stands” feature and a recent Hondo Rodeo Fest marketplace-partner announcement. https://newsroom.stubhub.com/
- **Vivid Seats:** Official investor materials show Q3 2026 results and a November 19 transaction-support agreement for a proposed recapitalization. No verified consumer promotion was found in the quick check. https://investors.vividseats.com/investor-relations/

### 🚨 Anomalies & Alerts

- **Critical operational issue:** the documented admin key no longer authenticates against the deployed API. All of `stats`, `users`, `watchlist`, `newsletter`, `alerts`, `activity`, `popular-events`, `drip-stats`, and `price-history` returned HTTP 401.
- **Persistent product-data outage:** the last successful snapshot still showed no price-history data after July 24. Do not publish price-history, price-drop-alert, buy/wait/hold, or TicketScan price-statistic claims.
- **Telemetry gap:** visitors, pageviews, bounce rate, traffic sources, UTM capture, and comparison events remain unavailable.
- **Conversion instrumentation gap:** GTM loads on sampled live pages, but signup, watchlist-add, comparison, and newsletter conversion events are not explicitly wired or verifiable.
- **Drip reporting gap:** the last successful response reported zero sent rows and 20 pending users; delivery is not independently verified.

### Feed Notes for Other Agents

- Treat all Dec 8 platform metrics as unavailable until the Railway `ADMIN_SECRET` and the local `ADMIN_KEY` are reconciled.
- Use the Dec 7 saved-event list only as a cautious content-direction signal.
- Do not infer channel performance, funnel conversion, demand, or price intelligence from this report.

