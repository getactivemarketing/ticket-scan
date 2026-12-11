# TicketScan Weekly Report — Week of 2026-12-04

**Prepared:** 2026-12-11  
**Scope:** Internal planning report for Dec. 4–10, using the live admin API on Dec. 11 and repository/deployed-site checks.  
**Important:** Visitor, pageview, channel, funnel, paid-media, and email-open data are not exposed by the current analytics stack. They are marked `N/A`, not estimated. Price-tracking and alert metrics are not valid product-performance signals while the known outage remains.

## Executive Summary

- The live product snapshot is **282 registered users, 262 watchlist rows, 159 users represented in the watchlist, and 8 active newsletter subscribers**. The admin API reports 3 users in its rolling seven-day window and 1 watchlist add since Dec. 4.
- Acquisition and funnel performance remain unmeasurable: GTM loads on the homepage, dashboard, and watchlist, but the frontend contains no confirmed signup, watchlist-add, newsletter, onsale-click, seller-click, or UTM events.
- The largest observable segment is registered users with no watchlist (**123 of 282** returned users); 142 have 1–2 rows and 17 have 3+ rows. This supports an activation-first plan, but not a retention claim.
- The product-status restriction still applies: price history, price movement, target-price alerts, and buy/wait guidance must not be used in product or marketing copy. Current verified value is event discovery, onsale/presale timing, watchlists, and venue research.
- Drip stats remain empty while pending users include people beyond the scheduled 3-, 7-, 14-, 21-, and 30-day windows. Verify cron/SMTP before sending or scaling lifecycle campaigns.

## Growth Metrics

| Metric | This Week | Last Week | WoW Change | MoM Change |
|---|---:|---:|---:|---:|
| Unique Visitors | N/A | N/A | N/A | N/A |
| New Signups | 3 rolling 7-day API count | 1 observed in prior report | Directionally higher; windows differ | N/A |
| Total Registered Users | 282 | 279 on Dec. 4 report | +3 | N/A |
| Watchlist Items Added | 1 since Dec. 4 | 0 observed in prior report | +1 observed | N/A |
| Active Watchlist Users | 159 | N/A | N/A | N/A |
| Price Comparisons | N/A; unavailable and not instrumented | N/A | N/A | N/A |
| Active Newsletter Subscribers | 8 | 8 | Flat | N/A |
| Price Alerts Triggered | 0; not a valid demand signal while tracking is down | 0 | Not interpretable | Not interpretable |

**Definitions:** “New signups” is the API’s rolling seven-day count, not a fixed calendar-week aggregate. “Active watchlist users” is the number of distinct user emails in the current watchlist export. The API does not expose daily historical snapshots, so exact WoW/MoM deltas are unavailable.

## Funnel Conversion Rates

| Step | This Week | Last Week | Change |
|---|---:|---:|---:|
| Visit → Search | N/A | N/A | N/A |
| Search → Compare | N/A; no event telemetry and comparison feature unavailable | N/A | N/A |
| Compare → Signup | N/A | N/A | N/A |
| Signup → Watchlist Add | N/A; cohort join not exposed | N/A | N/A |
| Watchlist → Return Visit | N/A | N/A | N/A |

## Traffic by Channel

Unavailable. No visitor export, UTM persistence, attribution fields, or channel report exists.

| Channel | Visitors | Signups | Conversion |
|---|---:|---:|---:|
| Organic | N/A | N/A | N/A |
| Direct | N/A | N/A | N/A |
| Paid | N/A | N/A | N/A |
| Social | N/A | N/A | N/A |
| Email | N/A | N/A | N/A |
| Referral | N/A | N/A | N/A |

## Content Performance

Top pages, conversion rates, and high-traffic/low-conversion pages are unavailable. Add pageview and conversion events before using this section for editorial or SEO decisions.

## Event Trends

The admin popular-events endpoint is a current watchlist aggregate, not a weekly trend. Current leaders by venue/city signal are Madison Square Garden/New York (23 rows), Sphere/Las Vegas (12), AT&T Stadium/Arlington (8), Barclays Center/Brooklyn (8), Scotiabank Arena/Toronto (8), and Wrigley Field/Chicago (8). The most repeated event-level rows include Harry Styles, Ariana Grande, World Cup matches, and Noah Kahan. These are registered-user watchlist signals only; they are not anonymous demand or price movement data.

## Email Performance

| Metric | Result |
|---|---|
| Drip sends | 0 reported |
| Drip opens/clicks/bounces | Not exposed |
| Active newsletter subscribers | 8 |
| New subscribers since Dec. 4 | 0 |
| Price-alert engagement | Not applicable while tracking is down |

The drip endpoint lists pending users past several scheduled windows with `last_email_sent: 0`. Treat delivery as unverified until SMTP and cron logs show a controlled test.

## Paid Media Summary

Spend, CPA, ROAS, and campaign conversion are unavailable. Hold broad paid acquisition until UTM persistence and signup attribution are live.

## Key Insights

1. **Activation is the clearest observable opportunity.** 123 returned users have no watchlist row, while only 17 have 3+ rows. Instrument signup completion and first watchlist add before redesigning the funnel.
2. **The platform has a discovery/research story, not a measurable pricing story right now.** The reportable product surface is event discovery, onsale/presale timing, venue guides, and saved events.
3. **Measurement debt is blocking channel decisions.** Live GTM installation is present, but there is no proof that conversion events fire or that source/medium/campaign survives into backend records.

## Recommendations for Next Week

- **Content:** Publish one SeatGeek-neutral research comparison and venue/onsale guides tied to verified event data; omit price intelligence claims.
- **SEO:** Add measurement acceptance criteria to every new page: pageview, event-view, onsale CTA, and outbound-seller click.
- **Paid:** Do not scale. Run only a tagged, low-budget test after attribution is validated end-to-end.
- **Email:** Verify the drip job and SMTP delivery with an internal test; rewrite lifecycle copy around event discovery, onsale dates, saved events, and venue context.
- **CRO:** Add `signup_complete`, `watchlist_add`, and `newsletter_subscribe` pushes after confirmed API success; then measure the 123-user activation segment.
- **Growth:** Build a cohort query for signup date, first watchlist add, last activity, row count, and newsletter status.
- **Engineering:** Add daily first-party aggregates and UTM capture without sending email addresses, tokens, target prices, or raw API responses to GTM.

## Handoffs

- Customer behavior: [customer-behavior-2026-12-11.md](customer-behavior-2026-12-11.md)
- Competitor deep dive: [competitor-seatgeek-2026-12-11.md](competitor-seatgeek-2026-12-11.md)
- Tracking audit: [tracking-audit-2026-12-11.md](tracking-audit-2026-12-11.md)
- Content comparison spec: [comparison-spec-ticketscan-vs-seatgeek-2026-12-11.md](comparison-spec-ticketscan-vs-seatgeek-2026-12-11.md)
