# Content Performance Review — Week of December 7, 2026

## Executive result

A defensible top-five traffic or conversion ranking cannot be produced from the available data. The repository contains no GA4/GSC page export, and the Dec. 7 tracking validation confirms that GTM loads but custom conversion events and UTM capture remain unverified. The admin API can report product counts, but it cannot rank page traffic, bounce rate, signup rate, watchlist-add rate, or outbound seller clicks.

The table below is therefore a prioritized editorial watchlist, not measured performance.

## Top five pages / assets to prioritize

| Rank | Asset | Evidence-based reason | Current status | Action this week |
|---|---|---|---|---|
| 1 | `world-cup-2026-ticket-guide` | The 2026 event is now past; its search intent can be redirected to the live Brazil 2027 opportunity | Needs freshness correction | Add post-event note and link to Brazil 2027 sales-phase content |
| 2 | `how-to-compare-ticket-prices-after-fees` | Directly matches the still-valid product role: compare event/listing terms and verify all-in checkout totals | Draft exists Dec. 7 | Add lead-magnet CTA; verify source links; publish after editorial review |
| 3 | `/venues/barclays-center` | Recent sourced refresh identifies concrete bag-policy and arrival utility | Refresh proposal ready Dec. 4 | Implement proposal only after normal code review |
| 4 | `/venues/camp-randall-stadium` | Bowl-season and college-football relevance; proposal adds verified travel utility | Refresh proposal ready Dec. 5 | Implement official travel-center links and FAQ |
| 5 | Soccer/category and city pages | Brazil 2027 sales phase creates a timely discovery path, but current event and sales facts need source checks | No page-level performance available | Add a sourced editorial module or blog links; do not add unsupported inventory claims |

## Bottom five / attention queue

These are not proven bottom performers; they are the five highest-risk areas based on freshness, product-status conflicts, or missing measurement.

| Priority | Asset / area | Risk | Action |
|---|---|---|---|
| 1 | Any page promising price tracking, price history, price trends, alerts, or buy/wait calls | Publicly false while price feeds are down | Audit and remove those claims; use event discovery, onsale data, venue guidance, and general buying advice |
| 2 | 2026 World Cup landing pages | Outdated after July 2026 | Add completed-event framing and route readers to Brazil 2027 where factually relevant |
| 3 | `best-time-to-buy-concert-tickets` | Existing title can imply unsupported timing evidence | Reframe as a general planning and checkout checklist; remove TicketScan-derived timing claims |
| 4 | City × category pages with thin or stale event feeds | Risk of near-duplicate content and no current event utility | Keep only qualifying pages with current events; add city-specific venue, transit, or onsale facts; omit pages without real content |
| 5 | All conversion CTAs | Cannot assess conversion because named events and UTM capture are absent | Instrument signup, watchlist add, search/compare where available, newsletter subscribe, onsale view, and outbound ticket click before declaring winners |

## What is measurable now

- GTM container presence: pass on sampled homepage, dashboard, and venue routes.
- Custom conversion delivery: unverified / not implemented in the latest validation.
- UTM capture: not found.
- Dec. 3 admin snapshot: 279 users, 261 watchlist items, 8 active subscribers; these are platform counts, not page conversions.
- Price-history endpoint: newest record remains July 24, 2026; do not use price-derived content claims.

## Required analytics repair before next ranking

1. Add typed events for `page_view`, `search_submit`, `onsale_view`, `signup_complete`, `watchlist_add`, `newsletter_subscribe`, and `outbound_ticket_click`.
2. Persist first-touch and latest-touch UTM fields without sending email addresses or auth data.
3. Export page-level sessions, engaged sessions/bounce rate, conversions, and landing-page source by date.
4. Reconcile analytics conversions with admin activity and newsletter rows.

## Sources and evidence

- [Tracking validation — Dec. 7, 2026](./analytics/tracking-validation-2026-12-07.md)
- [Tracking validation — Dec. 5, 2026](./analytics/tracking-validation-2026-12-05.md)
- [Anomaly alerts — Dec. 4, 2026](./analytics/anomaly-alerts-2026-12-04.md)
- [Barclays Center refresh proposal](./content/refresh-proposals/2026-12-04-barclays-center.md)
- [Camp Randall refresh proposal](./content/refresh-proposals/2026-12-05-camp-randall-stadium.md)
