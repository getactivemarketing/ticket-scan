# TicketScan Weekly Report — Week of 2026-12-26

**Prepared:** 2027-01-01  
**Scope:** Internal planning report. The requested `analytics-tracking`, `customer-research`, and `competitor-alternatives` skills are not installed in this workspace; this report uses a manual fallback based on the deployed-admin snapshots, repository/source checks, existing daily reports, and current official Gametime pages.

## Executive Summary

- The latest verified totals are **285 registered users**, **265 saved watchlist rows**, and **8 active newsletter subscribers**. The week added **1 signup** and **0 watchlist rows**; volume is too low for a growth conclusion.
- **Measurement remains the primary constraint.** Unique visitors, pageviews, traffic sources, UTM attribution, funnel conversion, outbound seller clicks, paid performance, and email opens are unavailable or unverified.
- Activation is the clearest measurable opportunity. The latest complete cohort analysis found **123 registered users with no saved item** and **17 users with 3+ saved items**; first-save UX should be the next CRO test.
- Price tracking is still down. The newest of 202 price-history rows is **2026-07-24 20:01 UTC**. No public copy may claim current TicketScan pricing, price history, trends, alerts, or buy-timing recommendations.
- Gametime is strong at the last-minute transaction step: mobile purchase/access, all-in pricing, and published delivery/entry protections. TicketScan should differentiate earlier in the journey with verified event timing, venue research, and neutral seller handoff.

## Growth Metrics

The admin API does not expose reliable historical weekly or monthly aggregates. `N/A` means not instrumented, not zero.

| Metric | This Week | Last Week | WoW Change | MoM Change |
|---|---:|---:|---:|---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 1 observed | 1 observed | Flat | N/A |
| Total Registered Users | 285 | 284 | +1 / +0.4% | N/A |
| Watchlist Items Added | 0 observed | 1 observed | -1 / -100% | N/A |
| Active Watchlist Users | 161 in latest complete cohort | 161 prior available cohort | N/A | N/A |
| Price Comparisons | N/A; telemetry unavailable and feature status restricted | N/A | N/A | N/A |
| Newsletter Subscribers | 8 active | 8 active | Flat | N/A |
| Price Alerts Triggered | 0 recorded; feature unavailable | 0 recorded; feature unavailable | Not a performance signal | N/A |

### Current totals and data health

- Registered users: **285**
- Saved watchlist rows: **265**; these are saved items, not events with live price tracking
- Active newsletter subscribers: **8**
- Price-history rows: **202**; newest row **2026-07-24 20:01 UTC**
- Drip stats: **0 sent rows reported** and **20 pending users** returned by the endpoint

## Funnel Conversion Rates

| Step | This Week | Last Week | Change |
|---|---:|---:|---:|
| Visit → Search | N/A | N/A | N/A |
| Search → Compare | N/A | N/A | N/A |
| Compare → Signup | N/A | N/A | N/A |
| Signup → Watchlist Add | N/A; no complete cohort query | N/A | N/A |
| Watchlist → Return Visit | N/A; no session telemetry | N/A | N/A |

Do not calculate funnel percentages from database totals. The frontend has no verified post-success conversion events, and the activity endpoint exposes only a limited recent slice.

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

## Content and Event Signals

- Top pages by traffic: **N/A** — no pageview feed.
- Top pages by conversion: **N/A** — no conversion events.
- High-traffic/low-conversion pages: **N/A** — no traffic or conversion denominator.
- Leading saved-event rows remain tie-heavy at **2 saves**: Harry Styles at Madison Square Garden, Ariana Grande at Barclays Center, NBA Finals inventory at Madison Square Garden, and repeated Harry Styles rows.
- Treat these as weak saved-interest hypotheses, not traffic rankings or market-demand claims.

## Email Performance

- Drip open rate, CTR, conversion, bounce, and delivery rate: **N/A**.
- The drip endpoint reports zero sent-stat rows and 20 pending users, including users beyond scheduled windows. Investigate cron/SMTP/logging before sending or optimizing the backlog.
- Active newsletter list: **8**. Earlier snapshots show test-origin records; clean the list before using it for campaign conclusions.
- Price-alert engagement: **N/A and not actionable** while the underlying product feature is down.

## Paid Media Summary

Spend, impressions, clicks, CPA, ROAS, and campaign-level conversion data are **N/A**. Do not infer paid performance from one signup or zero watchlist additions.

## Key Insights

1. **Measurement is the bottleneck.** GTM is present, but named signup, save, newsletter, comparison, search, and seller-click events are not verified.
2. **First-save activation is the best near-term experiment.** The previous complete cohort had 43.3% of registered users with no saved item; make the first save immediately useful with event timing and venue context.
3. **Lifecycle delivery is not trustworthy.** Twenty pending drip users and zero reported sends indicate an operational/observability problem, not zero customer interest.
4. **Gametime owns immediate purchase confidence.** TicketScan should own pre-purchase research: event discovery, onsale/presale timing, venue facts, and an honest outbound handoff.

## Recommendations for Next Week

- **Content:** Produce the Gametime comparison page from the attached spec; lead with research-vs-marketplace differences and general all-in-fee checking.
- **SEO:** Prioritize verified venue sections, capacities, access tips, event dates, and onsale/presale pages. Omit unsupported pricing claims.
- **Paid:** Require UTM naming and landing-page QA; hold CPA/ROAS conclusions until conversion events are exported.
- **Email:** Repair drip delivery and reporting first. Reframe future lifecycle copy around saved events, event timing, and venue utility.
- **CRO:** Test a post-signup “Find an event to save” module for the no-save cohort.
- **Growth:** Define activation as a confirmed first save, then add a second-session return event.
- **Engineering/Analytics:** Add typed success events, consent-aware first/last-touch UTM capture, activity pagination, daily aggregates, and drip health fields.

## Deliverable Index

- [Customer behavior analysis](customer-behavior-2027-01-01.md)
- [Gametime competitor deep dive](competitor-gametime-2027-01-01.md)
- [Tracking audit](analytics-tracking-audit-2027-01-01.md)
- [Gametime comparison-page spec](compare-page-spec-ticketscan-vs-gametime-2027-01-01.md)

## Sources

- [Daily dashboard — 2027-01-01](analytics/analytics-daily-2027-01-01.md)
- [Tracking validation — 2027-01-01](analytics/analytics-tracking-validation-2027-01-01.md)
- [Product status guardrails](PRODUCT-STATUS.md)
- [Gametime About page](https://gametime.co/company/about/)
- [Gametime Guarantee](https://gametime.co/policies/gametime-guarantee/)
- [Gametime Terms of Service](https://gametime.co/policies/terms-of-service/)
