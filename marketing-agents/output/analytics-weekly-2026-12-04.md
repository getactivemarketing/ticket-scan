# TicketScan Weekly Report — Week of 2026-11-30

**Prepared:** 2026-12-04  
**Scope:** Internal planning report. Latest complete operating snapshot: 2026-12-03.  
**Data limitation:** The admin API does not expose visitors, pageviews, acquisition source, UTM values, bounce rate, comparison events, or historical daily aggregates. Those fields are marked `N/A`, not estimated.

## Executive Summary

- Product data shows **279 registered users, 261 watchlist items, and 8 active newsletter subscribers** as of the latest snapshot.
- Only **one signup** was observed in the latest rolling seven-day window; no watchlist additions or newsletter subscriptions were observed in the latest daily snapshot. This is a small, incomplete activity sample, not a traffic estimate.
- GTM loads on the site, but signup, watchlist-add, newsletter, outbound-click, and other conversion events are not instrumented. Funnel and channel decisions are therefore not measurable.
- The price-tracking system remains unavailable. Price history is frozen at July 24, 2026; price movement, alert, comparison, and buy-timing KPIs must not be used for marketing claims.
- Drip reporting is empty while users remain pending beyond scheduled windows. Delivery and SMTP execution need verification before any re-engagement campaign is scaled.

## Growth Metrics

| Metric | This Week | Last Week | WoW Change | MoM Change |
|---|---:|---:|---:|---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 1 observed in rolling 7 days | N/A | N/A | N/A |
| Total Registered Users | 279 | 278 on 2026-12-02 | +1 since 12/02 | N/A |
| Watchlist Items Added | 0 observed in latest daily window | N/A | N/A | N/A |
| Active Watchlist Users | N/A | N/A | N/A | N/A |
| Price Comparisons | N/A; feature unavailable | N/A | N/A | N/A |
| Active Newsletter Subscribers | 8 | 8 | Flat in latest snapshot | N/A |
| Price Alerts Triggered | 0 recorded; not a valid demand signal while tracking is down | N/A | N/A | N/A |

## Funnel Conversion Rates

| Step | This Week | Last Week | Change |
|---|---:|---:|---:|
| Visit → Search | N/A | N/A | N/A |
| Search → Compare | N/A; no event telemetry and pricing feature unavailable | N/A | N/A |
| Compare → Signup | N/A | N/A | N/A |
| Signup → Watchlist Add | N/A; user-level cohort join is not exposed | N/A | N/A |
| Watchlist → Return Visit | N/A | N/A | N/A |

## Traffic by Channel

Unavailable. No analytics export, UTM persistence, visitor endpoint, or signup attribution is connected to the reporting workflow.

| Channel | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

## Content and Event Signals

Page traffic, conversion rate, and bottom-page analysis are unavailable. The admin popular-events endpoint is a current aggregate of watchlist rows, not a weekly trend. Its latest tied signals include:

- Harry Styles: Together, Together — Madison Square Garden, New York
- Ariana Grande: The Eternal Sunshine Tour — Barclays Center, Brooklyn
- NBA Finals: TBD at New York Knicks — Madison Square Garden, New York

These are directional product signals only; repeated event rows are separate event IDs and should not be treated as unique-visitor demand.

## Email Performance

| Metric | Status |
|---|---|
| Drip sends | 0 reported in latest stats response; delivery is unverified |
| Drip opens/clicks/bounces | Not exposed |
| Active newsletter subscribers | 8 |
| Price-alert engagement | Not applicable while price tracking is down |

## Paid Media Summary

Spend, CPA, ROAS, campaign performance, and conversion by platform are unavailable. Do not scale paid acquisition until event instrumentation and the first-party onboarding path are validated.

## Key Insights

1. **Measurement is the immediate growth constraint.** GTM presence proves only that the container loads; it does not prove conversions are sent or attributed.
2. **The retention loop is unverified.** Watchlist totals exist, but there is no reliable return-visit, search, outbound-click, or email-engagement data.
3. **The product message should stay focused on discovery.** Current verified value is finding events, saving them, checking onsale/presale timing, and using venue guides—not price intelligence.

## Recommendations for Next Week

- **Content:** Publish event-discovery and venue-guide content tied to verified upcoming events; avoid price-history, alert, and “best time to buy” claims.
- **SEO:** Add a measurement checklist to the next page rollout: indexed URL, pageview event, outbound seller click, and onsale CTA interaction.
- **Paid:** Hold broad paid spend until UTM persistence and signup attribution are live; use only clearly tagged, small tests afterward.
- **Email:** Verify cron and SMTP delivery with a small internal test, then rewrite the first drip emails around search, watchlists, onsale dates, and venue research. Remove price-alert promises.
- **CRO:** Instrument confirmed-success events before changing page copy or layout. Prioritize signup completion, watchlist add, newsletter subscribe, and outbound seller click.
- **Growth:** Build a cohort report from durable event tables: signup date, first watchlist add, last activity, watchlist count, and newsletter status.
- **Engineering:** Add a typed `dataLayer.push` helper, persist UTM parameters, and expose daily aggregates in the admin API.

## Handoffs

- Customer segmentation: [customer-behavior-2026-12-04.md](customer-behavior-2026-12-04.md)
- Gametime deep-dive: [competitor-gametime-2026-12-04.md](competitor-gametime-2026-12-04.md)
- Tracking audit: [tracking-audit-2026-12-04.md](tracking-audit-2026-12-04.md)
- Comparison-page specification: [comparison-spec-ticketscan-vs-gametime-2026-12-04.md](comparison-spec-ticketscan-vs-gametime-2026-12-04.md)

