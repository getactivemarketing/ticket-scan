# Site architecture review — 2026-12-28

## Verdict

The current URL hierarchy is understandable and already supports a useful hub-
and-cluster model. Do not introduce a second parallel hierarchy for artists,
events, and “best time to buy” until current templates are cleaned up. The main
architecture issue is governance: the sitemap has grown to 741 URLs while the
weekly brief still describes 78 pages.

## Current crawl map

```text
/
├── /dashboard                         search / event discovery
├── /compare                           interactive listing comparison
├── /onsales                           onsale and presale calendar
├── /venues                            venue hub
│   └── /venues/{venue}                seating, capacity, access, events
├── /teams                             team hub
│   └── /teams/{team}                  team schedule and home venue
├── /tickets                           directory hub
│   ├── /tickets/{city}                city guide
│   ├── /tickets/{category}            category guide
│   └── /tickets/{city}/{category}     qualifying city/category guide
├── /world-cup-2026                    completed-event archive hub
│   └── /world-cup-2026/{stadium}      host-stadium archive
├── /blog                              editorial hub
│   └── /blog/{slug}                   buying guides and explainers
├── /how-it-works /faq /contact        trust and explanation pages
└── /watchlist /favorites /admin       private utility surfaces
```

## What works

- `/venues`, `/teams`, and `/tickets` are clear directory hubs.
- Venue pages link to city pages and related venues.
- City/category pages link to qualifying child combinations.
- The World Cup cluster has a dedicated hub and stadium pages.
- Canonicals are present on the major public templates.
- Robots excludes private and affiliate redirect routes.

## Recommended changes

### P0: make product-status governance part of the architecture

Create a shared public-copy allowlist/denylist test that scans all data and
rendered route source. SEO architecture cannot compensate for a page that makes
an unavailable product promise. Keep the current public information hierarchy,
but remove unsupported price/alert claims before adding new nodes.

### P1: add a small “Browse events” hub if navigation confirms the need

The current `/tickets` hub is the natural cluster root. Keep it as the single
directory rather than adding `/events` unless analytics shows users do not
understand “Ticket Guides.” If renamed, preserve `/tickets` and add a permanent
redirect only after checking internal links and Search Console.

### P1: make private routes clearly private

Private routes should be reachable for users but excluded from search through
metadata as well as robots. Robots is a crawl directive, not an index removal
guarantee. Add `noindex` to `/watchlist`, `/favorites`, `/event/[id]`,
`/admin`, `/login`, and `/register`; prevent arbitrary event IDs from rendering
soft-200 client shells.

### P1: give completed World Cup content an archive label

Use a visible “Historical 2026 archive” label and link from the main tickets and
venue hubs where useful. Keep the URLs stable, but remove live-commerce CTAs.

### P2: strengthen two-click paths

From the homepage, users should reach these in at most two clicks:

- venue guide: home → Popular Venues → venue;
- city/category: home → Browse → city/category;
- team: home/nav → Teams → team;
- onsale calendar: home/footer/nav → Onsale Calendar;
- buying guidance: home → Tips & Guides → article.

Run a rendered crawl to verify that mobile navigation exposes the same high-value
paths as desktop. Do not rely only on footer links for team pages.

## Proposed future cluster, after cleanup

```text
/artists
└── /artists/{artist}                 only verified, inventory-bearing pilots

/tickets/{seasonal-type}              only current, fact-rich seasonal hubs

/tickets/{city}/{venue}               only verified city/venue combinations
```

Do not add `/compare/{event-slug}` or `/best-time-to-buy/{category}` while the
underlying price data is unavailable. A high-volume URL family with thin or
unsupported content creates more crawl and trust risk than value.

## Ownership and monitoring

- SEO owner: sitemap count and index coverage.
- Product owner: public claims and feature-status gate.
- Data owner: venue/team IDs, facts, and freshness timestamps.
- Engineering owner: noindex, 404 behavior, canonical, and schema tests.
- Content owner: archive/freshness review for seasonal pages.
