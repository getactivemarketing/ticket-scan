# Site architecture review — 2026-12-21

## Current crawlable structure

```text
/
├── /tickets                         category/city discovery hub
│   ├── /tickets/{city}              city hubs
│   ├── /tickets/{category}          category hubs
│   └── /tickets/{city}/{category}   qualified city × category pages
├── /venues                          venue hub
│   └── /venues/{slug}               seating/capacity/schedule guides
├── /teams                           team hub
│   └── /teams/{slug}                team/venue/schedule pages
├── /onsales                         onsale/presale calendar
├── /world-cup-2026                  tournament hub
│   └── /world-cup-2026/{stadium}    stadium guides
├── /blog                            editorial hub
│   └── /blog/{slug}                 articles
├── /how-it-works, /faq, /contact    trust/help pages
├── /compare                         public interactive route; not in sitemap
└── /dashboard, /watchlist, /favorites, /event/{id}
    product/account routes; excluded from robots or noindex scope as configured
```

## Assessment

The top-level taxonomy is understandable and the primary hubs are one click from the public navbar/footer. Entity pages are generally within two to three clicks from a hub. Venue pages link to city pages, city pages link to venues and category pages, and team pages link to their home venue/city/category. The design is sound enough to keep.

The main architecture issue is not a new folder structure; it is **inconsistent indexability and hub authority**:

- The live sitemap has 743 URLs, but the task brief still describes 78 pages. Update agent documentation and reporting so page-quality checks cover the real surface.
- `/compare` is linked publicly and has SEO metadata, but is missing from the sitemap. Choose indexable vs noindex deliberately.
- There is no explicit public “browse all teams by league,” “browse all venues by city,” or “browse onsales by category” crawl hub beyond large hub pages. Add lightweight sections or filtered static hubs before inventing new page families.
- The homepage links selected venues/cities/categories, which is useful but can overweight the first items in hand-owned arrays. Ensure every important entity is reachable from a relevant hub and that ordering is not the only discovery path.
- Private/event paths are appropriately excluded from `robots.txt`, but keep their internal links from becoming the only route to important public event facts.

## Recommended changes

### P0: classify public routes

Create a small route inventory with `indexable`, `sitemap`, `canonical`, `data source`, and `owner` fields. Include `/compare`. Make the sitemap generated from that policy rather than having omission be accidental.

### P1: strengthen hubs

- `/venues`: group by city/region and link to every published venue guide.
- `/teams`: group by league and link to every published team page; include a short explanation of why team pages can include away events.
- `/tickets`: separate city and category paths with crawlable links to qualified combos only.
- `/onsales`: add links from relevant city/category/venue/team pages and include a clear “updated” convention.
- World Cup hub: after the tournament, preserve evergreen host-venue guides but demote or archive expired schedule language accurately.

### P1: avoid over-expansion

Do not add `/artist`, `/compare/{event}`, or `/best-time-to-buy` at scale yet. Each would add a large crawl surface, require stable entity/data quality, and currently conflict with the unavailable price dataset or unresolved artist identity problem.

### P2: improve navigation and conversion paths

On every public entity page, provide a consistent path:

```text
entity page → city/category/venue context → onsale details → seller link
```

Use one contextual CTA (“View event details” / “Check onsale details”) and avoid a price-alert CTA while Product Status is active.

## Handoff to CRO Agent

1. Replace stale “compare major platforms” and “never overpay” copy on home/how-it-works with the supported event-discovery/onsale/venue-guide value proposition.
2. Add one visible seller-disclosure sentence beside outbound event links: TicketScan is not the seller; verify inventory, fees and the final checkout total on the linked seller site.
3. Measure signup, watchlist-add, onsale-calendar click and outbound seller click events; the handoff notes that GTM loads but these events are not currently pushed.
4. Test `/compare` as a product funnel only after its data reliability is confirmed; otherwise route users to event discovery and seller links.
