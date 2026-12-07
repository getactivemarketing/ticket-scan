# Site architecture review — week of 2026-12-07

## Verdict

The URL structure is serviceable and the main public hubs are reachable within
two to three clicks. The architecture is already broader than the brief:
venues, teams, city/category parents, city×category combos, blog, onsales, and
World Cup pages produce 742 sitemap URLs. The next improvement is clearer
cluster linking and stronger quality controls, not another top-level section.

## Current information architecture

```text
Home
├── Events /tickets
│   ├── City /tickets/{city}
│   ├── Category /tickets/{category}
│   └── Qualified combo /tickets/{city}/{category}
├── Venues /venues
│   └── Venue /venues/{venue}
├── Teams /teams
│   └── Team /teams/{team}
├── Onsales /onsales
├── Tips /blog
├── World Cup archive /world-cup-2026
│   └── Stadium /world-cup-2026/{stadium}
├── Search /dashboard
├── Compare /compare (status-sensitive; review before promoting)
├── Help /faq and /how-it-works
└── Account /login, /register, /watchlist, /favorites
```

## Recommendations

### P0: align architecture copy with the actual product

`/compare` should either be renamed/reframed as “Review Listings” until
comparison data is reliable, or be kept out of prominent SEO promotion. The
World Cup route should be an archive/venue-guide hub now that the tournament
has ended. Remove alert/pricing CTAs from shared footer and newsletter modules.

### P1: strengthen cluster links

- Venue → city guide, related venues, associated team pages, and one relevant
  buying guide.
- City → mapped venues, qualifying categories/combos, associated teams, and
  onsale calendar.
- Team → home venue, city, league hub, and onsale calendar.
- Blog → one category/city hub and one venue/team detail page.
- World Cup archive → every stadium guide, seating/access guide, and current
  general ticket-buying FAQ; no active tournament-sale promise.

### P1: create a real hub for “Onsale dates”

`/onsales` is a differentiating, currently valid intent. Link to it from every
city/category/team template, expose filters by city/category, and add a short
definition paragraph explaining public onsales and presales. Keep the schedule
data date-specific and avoid implying seller inventory is guaranteed.

### P2: add a quality-aware sitemap policy

The sitemap should contain only pages that meet a minimum content/data gate.
Keep noindex for thin team pages and omit unresolved entities. Add automated
checks for stale World Cup sale language, forbidden price claims, empty event
feeds, duplicate canonical URLs, and orphan URLs.

### P2: preserve URL namespaces

Keep `/tickets/{city}` and `/tickets/{category}` for existing indexed URLs.
Use a new `/tickets/{city}/{venue}` route for a city×venue pilot rather than
overloading the one-segment namespace. Use `/events/{event-slug}` only after a
stable event ID and lifecycle/404 policy exist.

## Click-depth target

| User intent | Target path |
|---|---|
| Find a city event | Home → Events → City |
| Find a venue guide | Home → Venues → Venue |
| Find a team schedule | Home → Teams → Team |
| Find presales | Home → Onsales |
| Learn ticket-buying basics | Home → Tips/FAQ |
| Reach a city-specific venue | Home → Events → City → Venue |

## Visual review outcome

No new pillar page is required immediately. The architecture is coherent, but
navigation should funnel authority toward the valid differentiators—onsale
dates, verified venue information, schedules, and seller handoff—rather than
the currently unavailable price-history/alert surfaces.
