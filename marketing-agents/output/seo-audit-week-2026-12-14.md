# SEO Audit — Week of 2026-12-14

## Executive summary

Technical crawlability is healthy, but the site has a high-priority content-truth problem. The production sitemap contains **741 unique URLs**, not the 78 pages in the weekly brief: 242 venue detail pages, 261 team pages, 150 city×category pages, 22 blog posts, 16 World Cup venue pages, and the remaining indexes/static pages. All 741 sitemap URLs returned HTTP 200 in a production crawl, and no sitemap URL had zero inbound internal links.

The biggest SEO risk is not a broken sitemap. It is that several public templates and indexed documents still describe unavailable price comparison/history/recommendation capabilities. That creates misleading snippets, weakens trust, and conflicts with `marketing-agents/PRODUCT-STATUS.md`. Remove or rewrite those claims before expanding the index.

## Evidence and limitations

- Production checked: [ticketscan.io](https://www.ticketscan.io/), [robots.txt](https://www.ticketscan.io/robots.txt), [sitemap.xml](https://www.ticketscan.io/sitemap.xml).
- Crawl date: 2026-12-14.
- Sitemap crawl: 741/741 URLs returned HTTP 200; no duplicate `<loc>` values.
- Internal-link crawl: 741/741 pages fetched successfully; zero sitemap URLs had zero inbound links from other sitemap pages. 276 URLs had exactly one inbound link, mostly team pages linked from the team index; this is crawlable but not resilient.
- Representative live responses: homepage 308 KB / 0.38 s total, venue 99 KB / 0.43 s, city 69 KB / 0.29 s, team 56 KB / 0.30 s, World Cup venue 72 KB / 0.32 s.
- `npm test` in `web/`: 82 passed, 0 failed.
- Google Search Console, GA4, rank tracking, PageSpeed Insights field data, and the Rich Results Test were not available from this environment. No ranking, index-coverage, CWV, or rich-result claim is made.

## Findings ranked by impact

| Priority | Finding | Evidence | Recommendation |
|---|---|---|---|
| P0 | Public copy and structured metadata still overstate unavailable price capabilities | [`how-it-works/page.tsx`](../../web/src/app/how-it-works/page.tsx) still says “Compare Listings,” “compare prices,” and “never overpay”; [`compare/layout.tsx`](../../web/src/app/compare/layout.tsx) describes a live Ticketmaster/SeatGeek comparison tool; [`PriceChart.tsx`](../../web/src/components/PriceChart.tsx) still renders “Price History”; [`BuyRecommendation.tsx`](../../web/src/components/BuyRecommendation.tsx) still renders buy/wait/hold language. | Rewrite or noindex affected surfaces until the feature is operational. Preserve only verified event discovery, seller links, onsale/presale timing, venue facts, and neutral buying advice. Add regression tests for every public template and JSON-LD string. |
| P0 | Existing indexed content can keep stale claims alive after code cleanup | A live search result for [How It Works](https://www.ticketscan.io/how-it-works) still exposes “Compare Listings,” “price,” and “never overpay” language. The indexed result may lag code changes, but it shows the risk. | After cleanup, request recrawl in Search Console; update title/description/visible answer blocks together. Do not use removal requests as a substitute for fixing source content. |
| P1 | Scale has outgrown the stated audit model | Sitemap is 741 URLs: 242 venues, 261 teams, 150 combos, 22 blog posts, 16 World Cup venue pages, plus indexes/static pages. | Make the sitemap count and qualifying rules part of the weekly audit. Report each surface separately and monitor indexed-vs-submitted coverage. |
| P1 | Team pages are crawlable but many have only one inbound link | Internal crawl found no orphans, but 276 pages have exactly one inbound link. | Add league/category hubs and contextual links from city/venue pages where the relationship is verified. Keep team index pagination or a complete crawlable list. |
| P1 | Product-status guardrails are not enforced across all public components | Existing tests passed, but the current search pattern still finds stale strings in reusable components and non-SEO routes. | Add a repository-wide forbidden-claims test covering `web/src/app`, `web/src/components`, and public data. Exclude admin/internal reports only by explicit path. |
| P1 | Dynamic pages use live feed data but page quality can vary by inventory | Venue/city/combo pages render current events, but some venues have little or no Ticketmaster inventory. | Retain verified venue facts even when events are empty; make “no current events returned” explicit; noindex only pages lacking both verified facts and useful schedule content. |
| P2 | Current dates in sitemap are unevenly maintained | `sitemap.ts` uses a fixed 2026-09-30 content stamp for many surfaces while combo/team data have their own build stamps. | Keep stable dates for unchanged editorial data, but update the stamp when venue facts, section maps, or copy change. Do not use today’s date as a freshness signal. |
| P2 | Core Web Vitals remain unmeasured | Direct curl timings are fast, but they are not LCP, CLS, or INP. | Connect PSI/Search Console or run Lighthouse CI on homepage, venue, city, combo, team, and blog templates on mobile and desktop. Track p75 field data separately from lab data. |

## Checklist

### Crawlability and indexation

- [x] Public sitemap returned 200 and listed 741 unique URLs.
- [x] All 741 sitemap URLs returned 200 in the production crawl.
- [x] `robots.txt` returned 200, allows `/`, disallows account/admin/API/redirect surfaces, and points to the sitemap.
- [x] No sitemap URL had zero inbound links in the live HTML crawl.
- [ ] Search Console coverage, excluded URLs, discovered-not-indexed, and crawl stats: unavailable.
- [ ] External 404/backlink report: unavailable without Search Console/backlink data.

### Metadata and structured data

- [x] Representative homepage, venue, city, team, World Cup, blog, FAQ, and compare pages returned self-referencing canonicals.
- [x] Representative JSON-LD blocks parsed as JSON.
- [x] Venue, FAQ, breadcrumb, article, and event-list schemas are present on appropriate samples.
- [ ] Rich-result eligibility: not verified in Google’s test.
- [ ] Full all-template canonical/schema assertion: add to CI.

### Mobile, speed, and UX

- [x] Pages use responsive Tailwind layouts and viewport metadata is present.
- [ ] Mobile usability and CWV: not measured with PSI/CrUX.
- [ ] Slowest pages by real-user LCP/INP: not available.
- [ ] Form/conversion event tracking: handoff says GTM loads but signup, watchlist-add, and outbound-click events are not pushed.

### Content quality and duplication

- [x] Venue templates include capacity, named sections, FAQs, and event data.
- [x] City/category/combo pages include data-derived events and contextual links.
- [ ] Automated duplicate-sentence-rate report across all programmatic pages: not present in this audit.
- [!] Stale price/comparison language remains in public templates and legacy blog copy; this is the immediate content-quality issue.

## Recommended order of work

1. Remove or rewrite stale comparison, price-history, buy/wait/hold, and price-alert claims from public pages, components, JSON-LD, metadata, and legacy blog posts.
2. Add a forbidden-claims CI test and a “source fact / last verified” convention for dynamic SEO copy.
3. Connect Search Console and PSI/Lighthouse CI; establish baseline coverage and CWV by template.
4. Strengthen internal links to team pages with verified league/city/venue relationships.
5. Pilot one city×venue template with 10 pages only after the above gates pass.

## Handoff links

- [Programmatic expansion plan](./seo-programmatic-expansion-2026-12-14.md)
- [AI-search recommendations](./seo-ai-optimization-2026-12-14.md)
- [Site architecture review](./seo-site-architecture-2026-12-14.md)
- [Content/CRO handoffs](./seo-handoffs-2026-12-14.md)

