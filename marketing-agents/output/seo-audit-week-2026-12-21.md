# TicketScan SEO audit — week of 2026-12-21

Audit date: 2026-12-21  
Scope: `https://www.ticketscan.io`, repository at `/Users/samir/Sites/ticketscan`  
Platform: Next.js 16.1.1 on Vercel; event data is fetched from the deployed API at build/request time.

## Executive summary

The site is crawlable and the current route inventory is materially larger than the weekly brief says: the live sitemap contains **743 unique URLs** (1 home, 243 venue URLs, 262 team URLs, 191 ticket URLs, 23 blog URLs, 17 World Cup URLs, and 6 other public pages). Canonicals were present and self-referencing on the representative sample checked; `robots.txt` exposes the sitemap and blocks account/private/event redirect areas.

The highest-impact work is content/indexing hygiene, not new page generation:

1. **P0 — reconcile deployed public copy with Product Status.** The live homepage and `/how-it-works` still say TicketScan searches/compares Ticketmaster, SeatGeek and StubHub, and promise “never overpay” / ticket-deal language. The status file says price comparison/tracking claims are not currently valid. Search snippets are already surfacing this stale copy.
2. **P1 — add `/compare` to the sitemap or deliberately noindex it.** It is a public route with metadata and is linked in the footer, but `web/src/app/sitemap.ts` does not include it. Decide based on whether the live comparison experience is currently reliable; do not leave the route in an accidental middle state.
3. **P1 — audit the 743-page programmatic surface for factual freshness and thinness.** The team and venue expansions are useful, but the sitemap is now 10x the brief’s stated 78 pages. Keep only pages with verified facts, a real event/venue relationship, and a useful schedule or guide section.
4. **P1 — remove or revise stale blog claims.** `web/src/data/blog.ts` contains price-history, platform-price, price-drop and TicketScan-comparison claims. Existing tests protect a subset of route copy but do not prove that every indexed blog page obeys Product Status.
5. **P2 — improve hub linking.** Venue pages link to city pages and related venues; city pages link to venues and related city/category pages. Team pages link to home venue/city/category. There is no single strong, crawlable hub connecting all team → venue → city → category relationships, and `/compare` is not in the XML sitemap.

## Technical audit

| Check | Result | Impact | Evidence / next action |
|---|---|---:|---|
| Crawlability | Pass | — | `robots.txt` returns 200, allows `/`, and references `https://www.ticketscan.io/sitemap.xml`. |
| Sitemap validity | Pass with scope concern | High | Live sitemap returns 200, 743 unique `<loc>` values, no duplicates. Reconcile documentation and monitor growth. |
| Sitemap completeness | Needs decision | High | `/compare` is public, linked in the footer, and has metadata but is absent from `sitemap.ts`. Add it if indexable; otherwise add an explicit `noindex` policy. |
| Canonicals | Pass on sample | — | Self-canonical tags found on home, venue, city, team, World Cup, blog, FAQ and how-it-works samples. Run a full URL sample in Search Console. |
| Robots exclusions | Pass, verify intent | Medium | `/watchlist`, `/favorites`, `/event/`, `/api/`, `/admin`, `/login`, `/register`, `/go/` are disallowed. This is appropriate for private/redirect paths; confirm whether event pages should remain intentionally non-indexed. |
| 404 handling | Pass on synthetic test | — | `/does-not-exist` returned 404. Two intentionally invalid sample slugs also returned 404. |
| Mobile usability | Not measured | High | No authenticated PageSpeed result was available; the public PageSpeed endpoint returned HTTP 429. Run PSI/CrUX manually for home, a city, a venue, a team, a combo and a World Cup page. |
| Core Web Vitals | Not measured | High | Do not infer CWV from server response time. Sample HTML responses were ~85–490 ms, which is not LCP/INP/CLS. |
| Structured data | Generally strong | Medium | Organization/WebSite site graph, FAQPage, BreadcrumbList and route-specific JSON-LD exist. Validate rendered markup and remove any schema whose text makes unsupported product claims. |
| Metadata | Mixed | High | Canonicals/titles are present on samples. Deployed title/description snippets still carry stale “compare major platforms” positioning. |
| Internal links | Good basics, incomplete hubs | Medium | Homepage links venues/cities/categories; venue ↔ city and team → venue/city/category links exist. Add a crawlable “browse by city/category/team” hub and include `/compare` if indexable. |
| Duplicate/thin content | Risk | High | 243 venue, 262 team and 191 ticket URLs are templated. Current tests check data integrity but do not score unique factual coverage, event count, or answer depth per URL. |
| Broken links | Not fully crawled | Medium | No full 743-URL link crawl was run in this audit. Run a production crawl with redirects and outbound seller links recorded separately. |

## Inventory and route findings

The deployed sitemap counts are:

- `/venues`: 243 URLs including the hub (the repository now contains stadium and team-venue data beyond the old “24 venues” description).
- `/teams`: 262 URLs including the hub.
- `/tickets`: 191 URLs including the hub, city/category parents, and generated city × category combinations.
- `/blog`: 23 URLs including the hub.
- `/world-cup-2026`: 17 URLs including the tournament hub.
- Other public sitemap entries: home, privacy, terms, FAQ, how-it-works, contact and onsales.

Representative live pages returned HTTP 200 with self-canonicals: `/`, `/venues/msg`, `/tickets/new-york`, `/teams/new-york-yankees`, `/world-cup-2026/metlife-stadium`, and a blog page. The test suite passed all 83 tests, but that suite is not a substitute for a production crawl.

## Product-status compliance finding

This is the most important SEO/content issue because stale copy is already indexable. The live homepage and `/how-it-works` expose text such as “Search Ticketmaster, SeatGeek, and StubHub,” “Compare Listings,” “We Compare All Major Ticket Platforms,” and “never overpay.” The source also contains:

- `web/src/app/page.tsx`: Ticketmaster/SeatGeek/StubHub comparison claim.
- `web/src/app/how-it-works/page.tsx`: multi-platform comparison and “never overpay” copy.
- `web/src/app/compare/page.tsx`: price comparison UI and title.
- `web/src/components/PriceChart.tsx`: “Price History.”
- `web/src/data/blog.ts`: platform-price comparisons, price drops, price-history language and unsupported TicketScan comparison claims.

These should be classified into either (a) currently supported event discovery/onsale/venue-guide copy or (b) internal/disabled functionality. Public SEO copy should use “find events,” “review available listings on the seller site,” “check onsale and presale dates,” and general all-in-price advice. This audit does not recommend publishing any price-history, alert, buy/wait, or TicketScan price-statistic content.

## Prioritized implementation backlog

### P0 — this week

1. Update home, how-it-works, compare metadata/UI, FAQ headings and any rendered blog copy to match Product Status.
2. Re-crawl deployed HTML after deployment and compare title, description, H1, JSON-LD and visible copy against source.
3. Decide `/compare`: if the comparison route is not reliable, add `noindex,follow`, remove it from prominent SEO navigation, and explain the product limitation; if retained, make it an accurate event-listing comparison page and add it to `sitemap.ts`.

### P1 — next sprint

1. Add a build-time SEO data-quality gate for every indexable programmatic URL: required H1, unique title, canonical, verified location/entity, factual body fields, and either a non-empty schedule or a clear reason for the guide.
2. Add sitemap tests: every sitemap URL must resolve 200, canonical to itself, and be present in an approved route inventory; public indexable hubs such as `/compare` must be explicitly classified.
3. Run a full crawl of all 743 URLs and export: status, title length, description length, H1, canonical, word count, JSON-LD types, internal inlinks, and duplicate title/body hashes.
4. Refresh `CONTENT_LAST_MODIFIED` only when the underlying facts change. Current venue/city/category pages report the shared 2026-09-30 stamp while generated combos use their 2026-12-21 build stamp; document this difference and keep it intentional.

### P2 — later

1. Add breadcrumb navigation and “related” modules consistently to team and combo pages.
2. Add visible source/update notes for venue capacity, seating sections, onsale times and schedules.
3. Measure Search Console clicks/impressions by route family and add AI-feature reporting when available; do not use search appearance as a proxy for conversion.

## Checks run

- `cd web && npm test -- --test-reporter=spec`: **83 passed, 0 failed**.
- Live `robots.txt`: **200**.
- Live `sitemap.xml`: **200**, **743 unique URLs**.
- Representative production crawl: all selected valid pages **200** with self-canonicals; synthetic missing page **404**.
- Public PageSpeed endpoint: **HTTP 429**, so CWV remains unmeasured.

## Sources

- Live robots: https://www.ticketscan.io/robots.txt
- Live sitemap: https://www.ticketscan.io/sitemap.xml
- Live homepage: https://www.ticketscan.io/
- Live how-it-works: https://www.ticketscan.io/how-it-works
- Google AI search guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google generative-AI content guidance: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content/
