# Content Performance Review — Week of December 21, 2026

## Executive result

A measured top-five traffic or conversion ranking cannot be produced this week. The current admin API does not expose pageviews, landing pages, bounce rate, traffic sources, or page-level conversions, and the frontend still lacks verified `dataLayer.push`/`gtag` events for signup, watchlist add, newsletter subscribe, or outbound seller clicks. Treat all content rankings below as a prioritized editorial watchlist, not a traffic report.

The latest directional product signals are useful for planning: 284 registered users, 265 active watchlist rows, 8 active newsletter subscribers, one observed watchlist addition on December 21, and popular saved-event rows clustered around Harry Styles at Madison Square Garden, Ariana Grande at Barclays Center, NBA Finals inventory, World Cup archive inventory, and Noah Kahan. These are event-row signals, not page-performance or unique-user rankings.

## Top five assets to prioritize

| Rank | Asset | Evidence-based reason | Action |
|---|---|---|---|
| 1 | New 2027 Presale & Onsale Planner | Current presale/on-sale demand and a direct email-capture use case; it does not rely on disabled product features. | Design, gate, and link from event pages, the blog, and social. |
| 2 | Concert presale guide | SeatGeek and current 2027 tour activity confirm a live information need; TicketScan can add a venue-first workflow. | Draft with local-time, event-map, backup-section, and delivery checks. |
| 3 | `/venues/msg` | MSG is repeatedly represented in the latest saved-event rows, including Harry Styles and NBA Finals inventory. | Refresh with verified capacity, sections, entry, event layout, and current schedule facts. |
| 4 | `/venues/sofi-stadium` | AEW’s official announcement provides a verified 2027 event and dated sales timeline. | Add an event-specific guide proposal; do not write unsupported availability or price claims. |
| 5 | New Year’s Eve ticket checklist | Immediate seasonal intent and a clear practical use case. | Publish as a short guide or repurpose from the planner; link to city/category discovery pages. |

## Bottom five / attention queue

These are not proven bottom performers. They are the highest-risk areas based on freshness, measurement, duplication, or public-claim safety.

| Priority | Area | Risk | Action |
|---|---|---|---|
| 1 | Public pages and components that promise price tracking, price history, alerts, or buy/wait calls | Product-status conflict and search-snippet risk | Rewrite or quarantine; run a repository-wide forbidden-claims check. |
| 2 | World Cup 2026 landing pages | The tournament is complete as of July 2026 | Reframe as archive/reference content, verify dates, and avoid “upcoming” language. |
| 3 | Legacy “best time to buy” posts | Titles can imply unsupported TicketScan timing evidence | Reframe around planning windows, seat selection, fees, delivery, and seller terms. |
| 4 | Thin city × category pages | Programmatic pages can become near-duplicates when inventory is sparse | Keep only pages with current event utility and city-specific facts; omit or noindex pages that lack both. |
| 5 | All conversion CTAs | No reliable page-level conversion measurement | Instrument page view, signup, newsletter, watchlist add, onsale view, and outbound seller click before testing copy. |

## What is measurable now

- GTM container presence: confirmed on sampled live pages; tag firing is not verified.
- Pageview and traffic-source data: unavailable from the current admin surface.
- Conversion event stream: missing or unverified.
- Registered users: 284 as of the December 21 daily dashboard.
- Active watchlist rows: 265; these are saved items, not events with live price tracking.
- Active newsletter subscribers: 8.
- Drip delivery: 0 reported sends and 20 pending users; do not treat the nurture sequence as operational until delivery is verified.
- Price-history freshness: newest record remains July 24, 2026; no public content should draw current conclusions from it.

## Specific action list

1. Publish the 2027 Presale & Onsale Planner after editorial and product-status review.
2. Draft the concert presale guide with a venue-first planning workflow.
3. Create sourced refresh proposals for MSG and SoFi Stadium; write them under `marketing-agents/output/content/refresh-proposals/`, not directly into `web/src`.
4. Reframe World Cup 2026 pages as completed-event reference pages where appropriate.
5. Add typed events for `page_view`, `onsale_view`, `signup_complete`, `newsletter_subscribe`, `watchlist_add`, and `outbound_ticket_click`.
6. Export weekly page sessions, engaged sessions/bounce rate, landing source, and conversions before labeling content top or bottom.
7. Verify SMTP/cron delivery and replace stale drip copy that promises price alerts or savings reports.

## Handoff to SEO Agent

See [keyword-opportunities-week-2026-12-21.md](./keyword-opportunities-week-2026-12-21.md).

## Handoff to Email Agent

Use [lead-magnet-2026-12-21-2027-presale-onsale-planner.md](./lead-magnet-2026-12-21-2027-presale-onsale-planner.md). The sequence should teach event verification, local-time planning, venue layout, backup sections, delivery, and final checkout review. Do not promise price alerts, price history, or savings reports.

