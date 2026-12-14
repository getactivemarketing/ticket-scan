# Site Architecture Review — 2026-12-14

## Assessment

The current URL structure is coherent and crawlable. The `/tickets/[slug]` namespace efficiently supports city and category parents, while `/tickets/[city]/[category]` makes qualified combinations explicit. `/venues/[slug]`, `/teams/[slug]`, and `/world-cup-2026/[stadium]` are understandable entity paths. The sitemap and live crawl confirm that the system is functioning at 741 URLs.

The weak point is hierarchy depth and link equity, not URL syntax. Many team pages have only one inbound link, and venue/team/city relationships are not consistently surfaced as a navigable cluster. The site should add hubs and contextual links before adding another large template family.

## Recommended information architecture

```text
/
├── /tickets/                         ticket discovery hub
│   ├── /tickets/[city]               city hub
│   │   └── /tickets/[city]/[category] qualified city × category
│   └── /tickets/[category]           category hub
├── /venues/                          venue hub
│   └── /venues/[venue]               seating/access/event guide
├── /teams/                           team hub
│   └── /teams/[team]                 team schedule and home venue
├── /world-cup-2026/                  tournament hub
│   └── /world-cup-2026/[venue]       host-venue guide
├── /onsales/                         onsale calendar
├── /blog/                            editorial hub
└── /how-it-works, /faq, /contact     trust/help cluster
```

## Actions

### P0 — Fix trust consistency

Update `/how-it-works`, `/compare`, shared components, and affected blog copy so the architecture does not funnel users from an accurate FAQ into stale price-history or comparison promises.

### P1 — Add hub links

- On every team page, link to its verified home venue, city hub, league/category hub, and two related teams only when the data relationship is real.
- On every venue page, link to the city hub, verified home team pages, and two related venues.
- On city pages, link to the venues actually represented in the page’s data and to only the qualifying combo pages.
- On category pages, link to top qualifying cities and the category editorial guide.
- On the World Cup hub, keep all 16 host venues reachable in one crawlable section.

### P1 — Add a stable breadcrumb component

The code already emits breadcrumb JSON-LD on many surfaces. Standardize the visible breadcrumb labels and URLs through one component so visible navigation, canonical URLs, and JSON-LD cannot drift.

### P1 — Keep private/product routes out of discovery

Continue disallowing `/watchlist`, `/favorites`, `/event/`, `/api/`, `/admin`, `/login`, `/register`, and `/go/` in robots. Keep account pages `noindex` as defense in depth. Do not put event-detail routes into the sitemap until their content and freshness model are intentionally public.

### P2 — Treat `/compare` as a product route, not an SEO expansion anchor

While the comparison feed is not reliable, either rewrite `/compare` as a neutral seller-review explainer or keep it out of the primary SEO funnel. Do not generate event-specific comparison pages.

## Navigation depth target

Important public pages should be reachable within three clicks:

- Homepage → Tickets/Venues/Teams/World Cup → entity page.
- Homepage → Tickets → City or category → qualified combo.
- Homepage → Blog → guide → related entity or help page.

The live crawl found no orphaned sitemap URLs, but the one-link team pages show that crawlability is technically satisfied without enough contextual reinforcement. Measure internal-link counts by template in the weekly report.

## Architecture guardrails

- Generate only from verified data and qualifying inventory.
- Omit rather than guess at team/venue IDs.
- No Cartesian city×venue or artist expansion.
- No price-history, price-alert, or buy-timing page until the product-status restriction is removed and the data pipeline is validated.
- Keep `sitemap.ts` counts in the weekly report and fail CI on duplicate URLs.

