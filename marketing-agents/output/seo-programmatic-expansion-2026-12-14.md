# Programmatic SEO Expansion Plan — 2026-12-14

## Decision

Do not add a broad artist, event-comparison, or “best time to buy” template this week. TicketScan already has 741 sitemap URLs, and the product-status mismatch must be fixed before increasing crawl demand. The next safe experiment is a small, qualified city×venue guide pilot.

## Current surface

| Surface | Current count | Quality signal |
|---|---:|---|
| Venue detail pages | 242 | Strongest differentiated facts: capacity, sections, access, FAQs, event feed |
| Team detail pages | 261 | Stable attraction IDs; many pages have only one inbound link |
| City×category combos | 150 | Generated only from qualifying inventory; current count is 150, not 180/160 |
| City/category parents | 39 | Shared `/tickets/[slug]` namespace; must avoid city/category slug collisions |
| World Cup venue pages | 16 | Time-sensitive; keep match facts and dates sourced and current |
| Blog posts | 22 | Requires legacy-claim audit before new templated expansion |

## Prioritized opportunities

| Priority | Page type | Search potential | Competition | Template feasibility | Data requirements | Decision |
|---|---|---|---|---|---|---|
| 1 | `/tickets/[city]/[venue]` | High local intent | Medium | High | Verified city/venue mapping, capacity, sections, events, onsale data | Pilot 10 pages |
| 2 | Seasonal event-type hubs such as `/tickets/nfl-playoffs` | Medium/high seasonal | High | Medium | Dated event feed and a verified editorial intro | Build only for a real season and inventory threshold |
| 3 | `/events/[event-slug]` | High named-event intent | High | Medium | Stable event ID, date/venue, seller links, freshness | Pilot only for stable high-demand events |
| 4 | Artist landing pages | High in theory | Very high | Low/medium | Verified attraction index, event threshold, entity disambiguation | Defer; long-tail thin-page risk |
| 5 | `/best-time-to-buy/[category]` | High evergreen interest | High | Low while price data is down | First-party history or cited external research | Do not make data-driven pages now |
| 6 | `/compare/[event-slug]` | High commercial intent | Very high | Low while comparison feeds are unreliable | Current multi-source inventory/prices | Do not build now |

## City×venue pilot template

**Eligibility:** venue is mapped to the city, has an official capacity and named section data, and has either an upcoming event or a useful access/seating guide. Do not generate the Cartesian product.

**Required content:**

- Title: `{Venue} Tickets in {City} — Events, Seating and Onsale Dates`.
- One answer paragraph defining the venue, city, event types, and where to review current availability.
- Official capacity source and last-verified date.
- Named sections with a short sightline/access note.
- Current event list or a truthful “no upcoming events currently returned” state.
- Onsale/presale date and time when the feed supplies them.
- Links to the city page, venue guide, qualifying categories, and two relevant editorial guides.
- Seller disclosure and neutral “review current availability” CTA.
- BreadcrumbList, Place, and ItemList/Event schema only from rendered data.

**Quality gate:** noindex pages with no verified venue facts and no useful schedule. Reject pages whose intro, FAQs, section descriptions, and metadata are copied from another venue except for controlled labels. Sample 10 pages per build for duplicate sentence rate, stale dates, broken links, and forbidden claims.

## Test plan

1. Select 10 city/venue pairs with verified data and distinct current inventory.
2. Build behind a feature flag or `noindex` preview.
3. Validate canonical, breadcrumb, rendered facts, seller links, dates, mobile layout, and product-status wording.
4. Submit only after human review and Search Console baseline.
5. Expand to 50 only if crawl/index and engagement signals are healthy.

