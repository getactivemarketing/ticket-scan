# Programmatic SEO expansion plan — 2026-12-28

## Decision

Do not add a new mass page family this week. TicketScan already exposes 741
sitemap URLs, including 261 team detail pages, 242 venue detail pages, 188
ticket-guide detail URLs, 22 blog posts, and 16 World Cup stadium pages plus
their directory hubs. The next growth step should improve
truthfulness, freshness, and internal linking on those surfaces.

Google warns that scaled pages must add real value, not just combine feeds or
keywords ([policy](https://developers.google.com/search/docs/essentials/spam-policies)).

## Prioritized opportunities

| Priority | Page type | Search potential | Difficulty | Template feasibility | Data required | Decision |
|---|---|---|---|---|---|---|
| 1 | Venue × city reinforcement, existing `/venues/[slug]` | High, evergreen venue intent | Medium | High | verified capacity, sections, access, city relation, live events | Improve existing pages first |
| 2 | Team pages, existing `/teams/[slug]` | High for schedule and team-ticket queries | High | High | verified attraction ID, upcoming events, home venue, team facts | Maintain and deepen; no new route |
| 3 | City × category, existing `/tickets/[city]/[category]` | Medium/high long-tail | Medium | Medium | qualifying event count, unique city/category facts, live feed | Keep only qualifying combos; add QA |
| 4 | Artist pages `/artists/[slug]` | High for major touring acts | Very high | Medium | stable performer ID, tour/event feed, venue/date data, editorial facts | Pilot 10–20 only after data contract |
| 5 | Event-type hubs (`/tickets/nfl-playoffs`, festivals) | Medium/high seasonal | Medium | Medium | explicit taxonomy, current events, dates, unique guide | Add 2–3 only when inventory exists |
| 6 | City × venue (`/tickets/new-york/madison-square-garden`) | Medium/high local intent | Medium | High | venue-city ownership, events, transit, seating facts | Good next pilot, not mass-generate |
| 7 | Event comparison pages `/compare/[event-slug]` | High but volatile | Very high | Low | stable event identity, live listing data, seller data, canonical lifecycle | Defer while price feeds are down |
| 8 | “Best time to buy” `/best-time-to-buy/[category]` | High informational intent | High | Low | reliable longitudinal TicketScan price data | Do not publish until tracking returns |

## Template specs for approved pilots

### A. City × venue guide

**URL:** `/tickets/{city}/{venue}`

**Index only when:** the venue belongs to the city, has a verified venue ID,
and has at least three upcoming events or a substantial venue fact package.

**Required modules:**

- answer paragraph: what events the venue hosts and where to verify availability;
- verified address/capacity/section facts;
- next 5–10 upcoming events with date, time, and seller link;
- access and arrival guidance sourced from venue/transit facts;
- link to venue guide, city hub, relevant team pages, and onsale calendar;
- “availability and checkout totals can change on the seller site” disclosure.

**Do not include:** synthetic price ranges, price history, price alerts, or
unsupported “best time” advice.

### B. Small artist-page pilot

**URL:** `/artists/{slug}`

**Index only when:** a stable performer ID resolves to at least two upcoming
events, the name/classification match is verified, and the page has a distinct
editorial fact block beyond the API feed.

**Required modules:** performer name and category, upcoming event list, city and
venue links, onsale/presale fields when present, official seller links, and a
short fact-checked artist/tour description. Pages with no qualifying inventory
should be omitted or `noindex`, not padded.

### C. Seasonal event-type hub

**Examples:** `/tickets/nfl-playoffs`, `/tickets/music-festivals-2027`.

**Required modules:** definition of the event type, current qualifying events,
date/onsale explainer, city/venue cluster links, buyer-safety checklist, and a
clear “data current as of” timestamp. The page must expire, redirect, or become
an archive when its season ends.

## Expansion gates

Before adding any new indexable family, require:

1. a data source and freshness owner;
2. a minimum unique-content threshold;
3. a no-inventory behavior (`noindex`, omission, or useful archive);
4. canonical, sitemap, internal-link, and structured-data tests;
5. product-status copy scan;
6. a manual review of at least 10 generated pages;
7. a Search Console measurement plan.

## Suggested backlog

1. Add per-template “last verified” timestamps to existing venue/team/city
   pages.
2. Build the city × venue pilot for New York, Los Angeles, Chicago, and Toronto.
3. Add two seasonal hubs only after event counts and dates qualify.
4. Design the artist data contract and manually approve the first 10 artists.
5. Revisit event comparison and best-time pages only after price tracking has
   demonstrably returned and the product-status file is cleared.
