# TicketScan Daily Dashboard — 2027-01-02

**Collection note:** The requested `analytics-tracking` skill is not installed in this session. Metrics below come from the live admin API and deployed-site/source checks. The admin API does not expose visitor, pageview, source, bounce-rate, or durable conversion-event data, so unavailable values are not estimated.

## Key Metrics

| Metric | Today | Yesterday | 7-Day Avg | Trend |
|---|---:|---:|---:|:---:|
| Unique Visitors | N/A | N/A | N/A | — |
| New Signups | 0 | N/A | N/A | — |
| Watchlist Items Added | 0 observed | N/A | N/A | — |
| Price Comparisons Run | N/A | N/A | N/A | — |
| Newsletter Subscribers | 0 observed | N/A | N/A | — |
| Price Alerts Triggered | 0 | N/A | N/A | — |
| Drip Emails Sent | 0 | N/A | N/A | — |

`0 observed` means no qualifying row was visible through the current admin endpoints; it is not proof of zero anonymous activity. The activity endpoint only returns 20 recent rows and currently has no Jan 2 activity.

## Totals

- Total registered users: **285**
- Total current watchlist items: **265**
- Total active newsletter subscribers: **8**
- Total price-history records: **202** (newest record: 2026-07-24 20:01 UTC)

## Traffic Sources (24h)

| Source | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic Search | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No source/UTM attribution report exists in the admin API or frontend instrumentation.

## Top Pages (24h)

Unavailable. No page-view or bounce-rate report is exposed by the current analytics stack to this agent.

## Popular Events Being Tracked

The live `/api/admin/popular-events` endpoint returned a tie-heavy list; its first five rows were:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist rows
2. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist rows
3. Ariana Grande - The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 watchlist rows
4. NBA Finals: TBD at New York Knicks RD4 HM GM3 — Madison Square Garden, New York — 2 watchlist rows
5. Harry Styles: Together, Together — Madison Square Garden, New York — 2 watchlist rows

These are separate event IDs/dates, not deduplicated performer totals.

## Competitor Quick Check

- SeatGeek published a 2026 product-release recap highlighting conversational search, interactive maps, real seat views, and live listings as its 2027 direction. It also surfaced a New Year promotion: 20% off up to $25 through January 5, 2027. See [SeatGeek product recap](https://seatgeek.com/blog/2026-product-releases) and [promotion details](https://milled.com/seatgeek-partner-program/your-new-years-code-is-here-T9GHFpgOoRGW-u-5).
- StubHub posted a December 2026 User Agreement update; the changes take effect January 8, 2027. This is policy activity, not a product launch. See [StubHub newsroom](https://newsroom.stubhub.com/2026/12/16/update-to-the-stubhub-user-agreement/).
- No material Vivid Seats product launch was found in this quick scan; the visible result was a completed holiday giveaway page.

## 🚨 Anomalies & Alerts

1. **Analytics blind spot — high priority:** GTM loads, but signup, watchlist-add, newsletter, and price-comparison conversion events are missing or unverified. Visitor, page, source, UTM, and bounce metrics cannot be reported.
2. **Price data gap — critical operational issue:** 202 historical price rows exist, but the newest is from July 24, 2026. No current price trend or alert conclusion is valid.
3. **Drip reporting/operation — high priority:** `/api/admin/drip-stats` returned an empty sent-stat array and 20 pending users; delivery success cannot be confirmed.
4. **Data freshness:** The activity feed’s newest visible signup is December 31, 2026 and newest visible watchlist add is December 21, 2026. The endpoint is capped at 20 rows, so this is a reporting limitation as well as a possible activity gap.

## Handoff to Other Agents

- Content/SEO/Social/Paid/CRO/Email: do not use visitor, source, conversion, or price-performance metrics from this report; they are unavailable or stale.
- Product/engineering: prioritize durable conversion events plus UTM capture, a paginated activity/event aggregate, drip delivery status, and restoration of price-data ingestion.
