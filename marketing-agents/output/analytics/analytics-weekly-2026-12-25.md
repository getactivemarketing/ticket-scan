# TicketScan Weekly Report — Week of 2026-12-19

**Prepared:** 2026-12-25  
**Measurement window:** 2026-12-19 through 2026-12-25; API snapshot checked 2026-12-25  
**Scope:** Internal planning only. The requested `analytics-tracking`, `customer-research`, and `competitor-alternatives` skills are not installed, so this report uses a manual fallback: deployed admin API responses, repository/source checks, existing daily dashboards, and current primary-source SeatGeek research.

## Executive Summary

- The product database now contains **284 registered users**, **265 saved watchlist rows**, **161 users represented in the watchlist**, and **8 active newsletter subscribers**. The current API reports 1 signup in its rolling seven-day window and 1 new watchlist row in the report week; volume is too small for a durable growth conclusion.
- **Measurement remains the main operating constraint.** GTM loads on sampled routes, but visitor counts, pageviews, UTM attribution, funnel conversion, outbound seller clicks, paid performance, and email opens are not available from the current reporting layer.
- Activation is the clearest product opportunity: **123 registered users (43.3%) have no saved item**, while only **17 (6.0%) have 3+ saved items**. The next experiment should make the first save immediately useful with event timing and venue context.
- Price tracking remains down. The 202 historical price rows end on **2026-07-24**; current reporting must not describe price trends, price history, alerts, or buy-timing guidance.
- SeatGeek is widening the gap in AI-assisted discovery: its official 2026 recap cites ChatGPT, Google agentic search, Spotify, and Ask SeatGeek, alongside real-time inventory, seat maps, and seat-level context. TicketScan should differentiate on verified venue research, onsale/presale timing, and neutral pre-purchase planning.

## Growth Metrics

The admin API does not expose historical weekly/monthly aggregates. “N/A” means not instrumented, not zero. Signups use the API’s rolling seven-day count; watchlist additions use dated rows available in the current export. WoW is directional where the prior-week snapshot used a different boundary.

| Metric | This Week | Last Week | WoW Change | MoM Change |
|---|---:|---:|---:|---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 1 rolling 7d | 2 observed | Directionally down | N/A |
| Total Registered Users | 284 | 283 on 2026-12-18 | +1 / +0.4% | N/A |
| Watchlist Items Added | 1 | 2 observed | -1 / -50% | N/A |
| Active Watchlist Users | 161 | 159 in prior snapshot | +2 / +1.3% | N/A |
| Price Comparisons | N/A; feature unavailable | N/A | N/A | N/A |
| Newsletter Subscribers | 8 active | 8 active | Flat | N/A |
| Price Alerts Triggered | 0 recorded; feature unavailable | 0 recorded; feature unavailable | Not a performance signal | N/A |

### Current totals

- Registered users: **284**
- Saved watchlist rows: **265**; these are saved items, not events with live price tracking
- Registered users represented in watchlist: **161**
- Active newsletter subscribers: **8**; 8 total records
- Favorites: **36**
- Price-history rows: **202**; newest `2026-07-24T20:01:07Z`
- Triggered alerts: **0**; `/api/admin/alerts` returned HTTP 200 with zero rows
- Drip stats: **0 sent rows reported**, with **20 pending users** returned by the endpoint

## Funnel Conversion Rates

| Step | This Week | Last Week | Change |
|---|---:|---:|---:|
| Visit → Search | N/A | N/A | N/A |
| Search → Compare | N/A; comparison telemetry unavailable | N/A | N/A |
| Compare → Signup | N/A | N/A | N/A |
| Signup → Watchlist Add | N/A; no cohort query | N/A | N/A |
| Watchlist → Return Visit | N/A; no anonymous/session telemetry | N/A | N/A |

Do not calculate funnel percentages from user or watchlist totals. The frontend contains no verified post-success conversion events, and the activity endpoint is only a 20-row recent snapshot.

## Traffic by Channel

| Channel | Visitors | Signups | Conversion rate |
|---|---:|---:|---:|
| Organic | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

No GA4 export, GTM reporting feed, UTM persistence, or source-attributed admin report is connected to this workflow.

## Content Performance

- Top 10 pages by traffic: **N/A** — no pageview feed.
- Top 5 pages by conversion rate: **N/A** — no conversion events.
- Bottom 5 high-traffic/low-conversion pages: **N/A** — no pageview or conversion denominator.
- Safe content signal: watchlist rows cluster around Harry Styles, Ariana Grande, Noah Kahan, NBA Finals inventory, World Cup matches, and Madison Square Garden/Philadelphia/New York/Chicago venues. This is a weak saved-interest signal, not a traffic ranking.

## Event Trends

The popular-events endpoint is tie-heavy and ranks event rows, not unique performers or unique users. The leading returned rows are:

1. Harry Styles: Together, Together — Madison Square Garden, New York — 2 saves
2. Ariana Grande: The Eternal Sunshine Tour — Barclays Center, Brooklyn — 2 saves
3. NBA Finals: TBD at New York Knicks — Madison Square Garden, New York — 2 saves
4. World Cup: Croatia vs Ghana — Lincoln Financial Field, Philadelphia — 2 saves
5. Noah Kahan: The Great Divide Tour — Kia Center, Orlando / Citi Field, Queens — 2 saves

Biggest price movements: **N/A and must not be inferred**. New event traction: **N/A**; no complete event-view or search-event stream exists.

## Email Performance

- Drip open rate, CTR, conversion, bounce, and delivery rate: **N/A**.
- `/api/admin/drip-stats` returned an empty sent-statistics array and 20 pending users, including users 30+ days after signup. This is a delivery/observability defect, not evidence of zero interest.
- Active newsletter list: **8**. Sources in the current list: site-footer 4, api-test 1, homepage 1, onsales 1, test 1. Test-origin records should be reviewed before any campaign readout.
- Price-alert engagement: **N/A and not actionable** while the underlying feature is down.

## Paid Media Summary

Spend, impressions, clicks, CPA, ROAS, and campaign-level conversion data are **N/A**. Do not infer paid performance from the one recent signup or watchlist row.

## Key Insights

1. **Activation is measurable even though acquisition is not.** 43.3% of registered users have no saved item, and 6.0% have 3+ items. A first-save experiment is the best near-term growth test.
2. **The current saved-interest signal is concentrated but shallow.** The top API rows all have only 2 saves, so content should use these as hypotheses for venue/event pages, not as claims about demand.
3. **Lifecycle is not observable.** Twenty pending drip users and zero reported sends make optimization of subject lines or body copy premature; repair send logging and delivery first.
4. **SeatGeek is moving discovery into AI surfaces.** Its official 2026 materials emphasize ChatGPT, Google, Spotify, and conversational in-product search. TicketScan needs a fact-rich discovery layer that remains useful before the buyer chooses a marketplace.

## Recommendations for Next Week

- **Content:** Publish the SeatGeek comparison page using the attached spec; lead with event timing, venue sections, capacity, and planning context.
- **SEO:** Expand verified venue/event-timing pages and connect city/category pages to venue guides. Do not write price-statistic or price-alert pages while status is restricted.
- **Paid:** Require UTM naming and landing-page QA before spend is evaluated. Treat CPA/ROAS as unavailable until a source-attributed event feed exists.
- **Email:** Repair drip delivery observability; rewrite lifecycle CTAs around saving an event and checking onsale/presale timing, not price alerts.
- **CRO:** Test a post-signup “find and save an event” path for the 123-user no-watchlist cohort.
- **Growth:** Define activation as first successful save, then add a second-session event once session telemetry exists.
- **Engineering/Analytics:** Implement typed success events, UTM persistence, activity pagination, daily aggregates, and drip health fields.

## Sources and Evidence

- Live admin API checked 2026-12-25: `/api/admin/stats`, `/users`, `/watchlist`, `/newsletter`, `/alerts`, `/activity`, `/popular-events`, `/drip-stats`, `/price-history`.
- [Daily dashboard — 2026-12-25](../analytics-daily-2026-12-25.md)
- [Tracking validation — 2026-12-25](analytics-tracking-validation-2026-12-25.md)
- [Product status guardrails](../../PRODUCT-STATUS.md)
- [SeatGeek 2026 product recap](https://seatgeek.com/blog/2026-product-releases)
- [SeatGeek Ask SeatGeek announcement](https://seatgeek.com/press/seatgeek-launches-ask-seatgeek-bringing-conversational-ai-search-to-its-marketplace)
