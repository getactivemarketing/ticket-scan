# TicketScan Weekly Report — Week of 2026-12-12

**Prepared:** 2026-12-18  
**Scope:** Internal planning report. Sources are the latest deployed-admin snapshots, repository/source checks, prior agent reports, and a primary-source Gametime review. The requested `analytics-tracking`, `customer-research`, and `competitor-alternatives` skills were not available in this session; this report uses a manual evidence-based fallback.

## Executive Summary

- The product database moved from 282 to **283 registered users** and from 262 to **263 watchlist rows** in the latest available window. That is one signup and one watchlist addition: a positive movement, but too small to support a growth conclusion.
- **Analytics is still not decision-grade.** Unique visitors, pageviews, top pages, traffic sources, UTM attribution, comparisons, funnel conversion, outbound seller clicks, email opens, and ROAS are unavailable or unverified.
- GTM loads on sampled routes, but no explicit first-party `dataLayer.push`/`gtag` conversion events were found. The highest-leverage work remains typed conversion events plus a daily aggregate/reporting layer.
- The current product-status restriction remains active: price tracking is down, price history is stale since 2026-07-24, and no public copy may claim current pricing, price trends, price alerts, or buy-timing guidance.
- The watchlist-interest signal is tie-heavy: Harry Styles, Ariana Grande, NBA Finals inventory, World Cup inventory, and Noah Kahan appear in the leading rows, but the API ranks event IDs/rows rather than deduplicated performers or unique users.

## Growth Metrics

The current admin API does not expose reliable historical weekly or monthly aggregates. “N/A” means not instrumented, not zero. Current totals are measured database totals from the 2026-12-18 snapshot.

| Metric | This Week | Last Week | WoW Change | MoM Change |
|---|---:|---:|---:|---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 1 observed | 3 observed in prior available 7-day snapshot | Not comparable: windows differ | N/A |
| Total Registered Users | 283 | 282 on 2026-12-17 | +1 / +0.4% | N/A |
| Watchlist Items Added | 1 observed | 1 observed in prior available 7-day snapshot | Flat on available evidence | N/A |
| Active Watchlist Users | 159 (latest saved cohort analysis) | N/A | N/A | N/A |
| Price Comparisons | N/A | N/A | N/A | N/A |
| Newsletter Subscribers | 0 observed; 8 active total | 0 observed; 8 active total | Flat | N/A |
| Price Alerts Triggered | 0 recorded; feature unavailable | 0 recorded; feature unavailable | Not a performance signal | N/A |

### Current totals

- Registered users: **283**
- Watchlist rows: **263**; these are saved watchlist items, not events with live price tracking
- Active newsletter subscribers: **8**
- Price-history rows: **202**, newest row **2026-07-24 20:01 UTC**; historical-only and not suitable for current marketing
- Drip sends: **0 reported**, with **20 pending users** returned by the drip endpoint

## Funnel Conversion Rates

| Step | This Week | Last Week | Change |
|---|---:|---:|---:|
| Visit → Search | N/A | N/A | N/A |
| Search → Event View | N/A | N/A | N/A |
| Event View → Signup | N/A | N/A | N/A |
| Signup → Watchlist Add | N/A | N/A | N/A |
| Watchlist → Return Visit | N/A | N/A | N/A |

The API has no anonymous-session/event stream and the frontend has no verified conversion-event pushes. Do not calculate funnel percentages from database totals.

## Traffic by Channel

| Channel | Visitors | Signups | Conversion rate |
|---|---:|---:|---:|
| Organic | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

UTM capture/persistence was not found, and no GA4 export or source-attributed admin report is available.

## Content and Event Signals

### Top observed watchlist rows

The popular-events endpoint is tie-heavy, with leading rows at `watch_count: 2`. These are directional interest signals, not unique-user or performer-level rankings:

1. Harry Styles: Together, Together — Madison Square Garden
2. Ariana Grande: The Eternal Sunshine Tour — Barclays Center
3. NBA Finals: TBD at New York Knicks — Madison Square Garden
4. World Cup: Match 68, Croatia vs Ghana — Lincoln Financial Field
5. Noah Kahan: The Great Divide Tour — Kia Center / Citi Field rows

Top pages by traffic, top pages by conversion, and high-traffic/low-conversion pages are **N/A** because pageview and conversion data are not exposed.

## Email Performance

- Drip stats returned an empty sent-statistics array and 20 pending users, including users beyond the scheduled windows. Open rate, CTR, conversion, and delivery health are therefore unavailable.
- Newsletter active total is 8, with no new subscription observed in the latest window.
- Price-alert email engagement is not a usable metric while the underlying price-tracking feature is down and the alert endpoint has no current records.

## Paid Media Summary

Spend, CPA, ROAS, campaign, and platform data are **N/A**. Do not infer paid performance from signups or watchlist rows without UTM persistence and ad-platform/GA4 access.

## Key Insights

1. **Measurement is the bottleneck, not analysis technique.** GTM is present, but the site does not emit durable signup, watchlist-add, newsletter, onsale-CTA, or seller-click events. This prevents every team from distinguishing traffic from conversion.
2. **Activation is the clearest product opportunity.** The latest week produced only one observed signup and one watchlist add, while the latest saved cohort analysis found 123 registered users with no watchlist row and 159 users represented in 263 rows. The next activation path should be event discovery → save → onsale/presale utility.
3. **Lifecycle delivery is not trustworthy.** Zero reported drip sends plus 20 pending users indicates a cron, SMTP, or logging problem. Email performance optimization should wait until delivery counts are verifiable.
4. **Gametime owns immediacy and transaction confidence.** Its official product pages emphasize last-minute mobile purchase, all-in pricing, a purchase guarantee, and event/cancellation protections. TicketScan should own the earlier research layer: event discovery, onsale/presale timing, venue context, and neutral outbound handoff.

## Recommendations for Next Week

- **Content:** Draft the Gametime comparison page around “research before you buy,” with factual scope boundaries and a venue/onsale checklist. Do not compare TicketScan prices.
- **SEO:** Prioritize event-timing and venue-intent pages where TicketScan has verified facts: capacity, sections, presale dates, onsale dates, access, and nearby-event discovery.
- **Paid:** Hold optimization conclusions until UTM and conversion events exist. If campaigns run, add a strict tagged URL convention and report landing-page visits separately from conversions.
- **Email:** Do not send copy promising current price tracking or price-alert behavior. First verify SMTP/cron delivery and replace stale drip framing with event timing, saved-event organization, and venue guidance.
- **CRO:** Add a single post-signup “Find and save an event” path, then instrument successful signup and watchlist-add events.
- **Growth:** Segment the 123 registered/no-watchlist cohort once a complete cohort query exists; test a factual onsale/presale reminder and venue-guide utility path.
- **Engineering/Analytics:** Add typed event pushes, first-touch UTM capture, daily aggregates, and an admin report that reconciles backend rows to analytics events.

## Data and Tracking Audit Summary

- GTM container `GTM-T476F9S4`: present on sampled live routes.
- Signup, watchlist-add, comparison, newsletter-subscribe: missing/unverified.
- Onsale route: prior live checks found `/onsale` returning 404; verify before campaign use.
- UTM persistence: not found.
- Admin activity: latest endpoint is limited and cannot serve as a full event stream.
- Drip stats: empty sent rows; 20 pending users.

## Source Notes

- [2026-12-18 daily dashboard](analytics-daily-2026-12-18.md)
- [2026-12-18 tracking validation](analytics-tracking-validation-2026-12-18.md)
- [2026-12-11 customer behavior analysis](../customer-behavior-2026-12-11.md)
- [TicketScan product status](../../PRODUCT-STATUS.md)
- [Gametime official homepage](https://gametime.co/)
- [Gametime included-fees policy](https://support.gametime.co/en_us/includes-fees-prices-BJm5p211n)
- [Gametime Guarantee](https://gametime.co/policies/gametime-guarantee/)
