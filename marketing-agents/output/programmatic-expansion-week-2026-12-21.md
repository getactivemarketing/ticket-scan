# Programmatic SEO expansion plan — 2026-12-21

## Recommendation

Do not add another large page family this week. The current sitemap has 743 URLs, and the product-status restriction removes the strongest old differentiator (live price tracking/comparison). First make the existing venue, team, city/category, onsale and World Cup pages accurate and measurably useful. Expand only where a verified data source and a distinct user task exist.

## Prioritized opportunities

| Priority | Page type | Search potential | Competition | Template feasibility | Data requirement | Decision |
|---|---|---:|---:|---:|---|---|
| 1 | `/teams/[slug]` depth and refresh | High | High | High | Verified attraction ID, team class, home venue, upcoming event feed | **Improve existing family**, not a new type. Add team-specific schedule facts, venue link, onsale detail and season context only when present. |
| 2 | `/venues/[slug]` depth and refresh | High | High | High | Official capacity/sections, venue ID, live schedule, city | **Improve existing family.** The current venue data is a strong defensible asset; add source/update notes and event availability states. |
| 3 | `/tickets/[city]/[category]` | Medium-high | Medium-high | High | Generated combo qualification, city/category event feed, venue links | **Keep and strengthen.** Only publish when the qualifying feed still meets the threshold and the page has current event/venue content. |
| 4 | `/onsales/[date or category]` calendar slices | Medium | Medium | Medium | Confirmed onsale/presale timestamps | **Prototype one hub/filtered experience first.** Avoid hundreds of date pages until demand and crawl value are proven. |
| 5 | City + venue hubs | Medium | Medium | High | Existing city and venue data | **Add as navigational modules, not 24×185 pages.** Create one city page section listing its verified venues and teams. |
| 6 | Artist pages | High for headliners, very high competition | Very high | Low-medium | Stable attraction IDs, artist name disambiguation, event feed, editorial facts | **Defer.** The current team resolver pattern could support it, but only after an artist index and quality gate exist. No free-written “top artists” list. |
| 7 | Event-type pages (`/tickets/nfl-playoffs`, festivals) | Medium seasonal | High | Medium | Stable category taxonomy, current event feed, season dates | **Pilot only for categories with real feed volume and a factual seasonal brief.** Avoid season pages with no current inventory. |
| 8 | `/compare/[event-slug]` | High for marquee events | Very high | Low while price feeds are down | Stable event ID, current listings, canonical event identity, reliable seller links | **Do not build now.** It would invite unsupported price/comparison claims and create volatile thin pages. Reconsider after data recovery. |
| 9 | `/best-time-to-buy/[category]` | High | High | Low under current status | Valid longitudinal price data | **Do not build now.** This requires the currently unavailable price-history dataset. |

## Template specifications for the recommended work

### Existing team page quality gate

- H1: `{Team} tickets and schedule`.
- First paragraph: team, league, home venue and city from verified data.
- Factual modules: next events, onsale/presale details when supplied, home venue guide, city guide, seller links.
- Omit schedule claims when the feed is empty; do not pad with generic team copy.
- JSON-LD: BreadcrumbList and SportsTeam only if all required fields are present.
- Internal links: team → venue → city → league/category → onsale calendar.

### Existing venue page quality gate

- H1: `{Venue} tickets and seating guide`.
- Required facts: capacity, named section map, city, official-source note, venue ID and schedule state.
- Modules: sections, access/arrival tips, upcoming event schedule, related city/team pages, concise FAQ.
- If the live feed is empty, say that no upcoming Ticketmaster events were found and keep the guide factual; do not imply venue-wide inventory.
- JSON-LD: Place/LocalBusiness-style data only with verified address/capacity; BreadcrumbList; FAQPage only when FAQs are visible.

### City × category combo quality gate

- Publish only while the generated qualification threshold is met.
- H1: `{Category} in {City}: events and onsale dates`.
- First paragraph must state the city/category and what the page actually lists.
- Show event count/date freshness, venue list, and links to event/seller pages.
- Canonical self; noindex or remove from sitemap when the qualification fails.
- Never use stale “cheapest,” “best price,” or price-history wording.

### Future onsale slice pilot

- One route, such as `/onsales`, with server-rendered date/category filters and crawlable links.
- Do not create date query URLs in the sitemap until canonical/noindex behavior is tested.
- Show event name, venue, city, onsale/presale timestamp and seller link; indicate timezone explicitly.
- Add `ItemList` only when the visible list is complete and stable enough for crawlers.

## Stop conditions

Do not expand a page family if any of these are true:

- the page needs unavailable price history or a product price comparison;
- the route has no stable canonical entity ID;
- the current feed returns no qualifying events and the template would be mostly boilerplate;
- facts cannot be sourced from the venue/team/event data already verified by the project;
- the page would be discoverable only through the sitemap and not linked from a relevant hub.

## Handoff to Content Agent

- Refresh five high-value venue guides with source/update notes and one genuinely venue-specific seating/access answer each.
- Draft three factual team-page enrichments using only verified team/venue/schedule fields.
- Write one evergreen guide: “How to read an onsale and presale schedule,” covering timezone, presale code rules, queue expectations, fees and seller checkout verification. Do not mention TicketScan price history or alerts.
- Audit the five blog pages with titles/excerpts containing “price,” “price drop,” “price history,” or platform comparisons; propose compliant rewrites or retirement.
