# Programmatic SEO expansion plan — 2026-12-07

## Decision

Do not add a broad artist/team or price-comparison template this week. The site
already exposes 742 sitemap URLs and has an unresolved public-copy mismatch.
The next expansion should be one small, evidence-backed template after stale
claims are removed and index-quality monitoring is in place.

## Prioritized opportunities

| Priority | Page type | Search potential | Competition | Template feasibility | Data requirement | Decision |
|---|---|---|---|---|---|---|
| 1 | City × venue guide, `/tickets/[city]/[venue]` | High for local intent | Medium | High | Existing city, venue, capacity, sections, events | Pilot after cleanup |
| 2 | Event-type hub, `/tickets/nfl-playoffs`, `/tickets/music-festivals-2027` | Medium/high seasonal | High | Medium | Category taxonomy, dated event feed, verified editorial intro | Build only for qualified seasons |
| 3 | Team/artist landing pages | High in theory | Very high | Medium for teams, low for artists | Stable IDs, name resolution, events, uniqueness facts | Teams already exist; defer artists |
| 4 | High-volume event guide, `/events/[event-slug]` | High for named events | High | Medium | Stable event ID, date/venue, seller links, freshness | Pilot only with real demand |
| 5 | `/best-time-to-buy/[category]` | High evergreen interest | High | Low while price data is down | First-party price history or cited external research | Do not build now |
| 6 | `/compare/[event-slug]` | High commercial intent | Very high | Low while comparison feeds are unreliable | Current multi-source inventory/prices | Do not build now |

## Recommended pilot: city × venue guide

### URL and eligibility

`/tickets/{city}/{venue}` should be generated only when the venue is mapped to
the city and has at least one verified venue fact plus either upcoming events or
a useful seating/access guide. Do not generate every city × venue Cartesian
product.

### Required page fields

- Unique title: `{Venue} Tickets in {City} — Events, Seating and Onsale Dates`.
- One answer paragraph stating what the venue is, where it is, what event types
  it hosts, and where current availability is checked.
- Official capacity source and last research date.
- Named seating sections with a short sightline/access note.
- Upcoming events from the API, or a truthful “no upcoming Ticketmaster events
  currently returned” state.
- Onsale/presale date and time when supplied by the feed.
- City guide link, venue guide link, category links only when qualifying, and
  two relevant editorial links.
- Seller disclosure and a neutral CTA to review current availability on the
  linked seller site.
- BreadcrumbList, Place, and ItemList/Event schema only from rendered data.

### Quality gate

Noindex pages with no verified venue facts and no useful event schedule. Reject
pages whose intro, FAQs, section descriptions, and metadata are copied from
another venue except for controlled labels. Sample 10 pages per build for
duplicate sentence rate and broken internal links.

## Defer or reject

- `/best-time-to-buy/[category]`: current product status forbids TicketScan price
  history, trends, recommendations, and statistics. It could become a general
  ticket-buying advice series only if it is clearly non-TicketScan data and
  sourced, but that is content work rather than a programmatic data page.
- `/compare/[event-slug]`: do not create pages that imply current cross-platform
  price comparison while the feed is unreliable.
- Artist pages: team pages prove the ID-resolution pattern, but artists need a
  verified attraction index, deduplication, and a high threshold for upcoming
  events. A long tail of empty artist pages would recreate the scaled-content
  risk.

## Test plan for the pilot

1. Choose 10 city/venue pairs with verified data and distinct event inventory.
2. Build 10 pages behind a feature branch or noindex preview.
3. Validate canonical, breadcrumb, rendered facts, seller links, event dates,
   mobile layout, and no forbidden price/alert claims.
4. Submit the sample URLs for indexing only after a human review.
5. Promote to 50 pages if crawl/index and engagement signals are healthy; stop
   if pages are discovered but not indexed or event data is empty.
