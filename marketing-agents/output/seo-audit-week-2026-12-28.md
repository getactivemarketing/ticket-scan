# TicketScan SEO audit — week of 2026-12-28

## Executive summary

The site has a strong crawlable information architecture and the route code has
good foundations: canonical URLs are present on the major indexable templates,
the sitemap has no duplicate URLs, venue/team/city pages carry structured data,
and the frontend test suite passes (84/84 tests).

The largest risk is not missing schema. It is trust and claim consistency. Live
and indexed variants still expose World Cup price-history, price-alert, and
platform-comparison claims that contradict the current product status. Remove
or rewrite those claims before expanding the site. Google explicitly recommends
people-first, accurate content and warns against scaled pages that add little
unique value ([scaled-content policy](https://developers.google.com/search/docs/essentials/spam-policies)).

## Scope and method

- Repository review: `web/src/app`, `web/src/data`, route metadata, robots,
  sitemap, navigation, and existing copy-safety tests.
- Live HTTP checks on 2026-12-28 for the homepage, hubs, representative venue,
  city, category, FAQ, team, World Cup, private, and invalid routes.
- Live sitemap parsed for count, uniqueness, route families, and `lastmod`.
- Public search checks for `site:ticketscan.io` and relevant brand queries.
- Google PageSpeed Insights API attempted for mobile and desktop; both calls
  returned quota `429`, so no Core Web Vitals score is asserted here.

## Findings ranked by impact

### P0 — reconcile public copy with product status before more publishing

Google and the live site still expose stale claims such as price tracking,
price alerts, and cross-platform price comparisons on World Cup and older city
content. The current product-status file says these claims are false. Examples
found in the public search surface include `/world-cup-2026` language about
“what tickets actually cost,” “price alerts,” and a target-price notification;
the repository also still contains the same family of wording in
`web/src/data/worldcup.ts`.

Action:

1. Sweep rendered HTML, metadata, JSON-LD, data files, blog content, and shared
   components for `price alert`, `price history`, `track prices`, `buy now`,
   `within X%`, and claims of measured TicketScan price spreads.
2. Replace with the supported product: event discovery, seller links,
   onsale/presale dates, venue facts, and general fee/safety advice.
3. Deploy, request recrawls for the affected hubs, and inspect Search Console
   indexed snippets after the next crawl.
4. Extend the existing copy-safety tests to scan all public data and metadata,
   not only selected route files.

The current tests pass, but they do not cover `worldcup.ts`, all blog data, the
homepage metadata, or every shared component. A passing narrow test does not
prove that the deployed corpus is safe.

### P1 — sitemap scope is much larger than the weekly brief and needs an owner

The live sitemap contains 741 unique URLs, not 78:

| Route family | Live count |
|---|---:|
| `/teams/*` including hub | 262 |
| `/venues/*` including hub | 243 |
| `/tickets/*` including hub, city, category, and combos | 189 |
| `/blog/*` including hub | 23 |
| `/world-cup-2026/*` including hub | 17 |
| other static pages | 7 |
| **total** | **741** |

The count is not inherently a problem; it is a reporting and quality-control
problem. The brief's “78 SEO pages” is stale, and the team/venue surfaces now
dominate crawl budget and maintenance. Update agent prompts, dashboards, and
content QA to use the generated sitemap as the source of truth.

### P1 — `lastmod` policy is inconsistent with the live data cadence

`web/src/app/sitemap.ts` pins the main programmatic families to
`2026-09-30`, legal/help pages to `2026-10-03`, and uses generated timestamps
for teams, combos, and blog posts. The combo index was generated on
2026-12-28, so the sitemap is not globally stale, but the venue/city/category/
World Cup entries under-report later content revisions.

Action: store a revision date beside each data family, or compute a content
hash/revision manifest during the data build. Do not use the current timestamp
unless the content really changed. Keep the existing stable-date principle but
make it per dataset.

### P1 — private/client-only routes return 200 for invalid or unauthenticated URLs

The live checks returned `200` for `/event/foo`, `/admin`, `/login`,
`/register`, and `/watchlist`; `/does-not-exist` correctly returned `404`.
Robots disallows several private paths, which is helpful, but a soft-200 event
route can still be discovered from links and wastes crawl/debug signals.

Action:

- Add explicit `noindex, nofollow` metadata to all private layouts, including
  the event route.
- Make `/event/[id]` server-gated or return a real 404/redirect when the event
  is not available, rather than rendering a client shell for arbitrary IDs.
- Confirm that blocked paths are also excluded from internal XML/JSON-LD links.

### P1 — World Cup is now an archive, but some copy behaves like live commerce

The live hub correctly says the tournament wrapped on 19 July, 2026, but public
search results still show resale-price and alert CTAs. A completed-event hub
should pivot to a historical guide: host venues, match schedule/results,
transport/access, and lessons for future tournaments. Avoid current inventory,
current resale prices, and “set an alert” language.

### P2 — Core Web Vitals are unverified, not necessarily failing

The PageSpeed Insights API returned quota-exhausted `429` for both mobile and
desktop. No LCP, INP, or CLS number should be reported from this run. Google’s
recommended “good” thresholds are LCP ≤ 2.5s, INP < 200ms, and CLS < 0.1
([Core Web Vitals guidance](https://developers.google.com/search/docs/appearance/core-web-vitals)).

Action: use Search Console’s Core Web Vitals report for field data and run a
manual Lighthouse/Chrome trace from a clean mobile profile for homepage,
venue, city, team, and World Cup templates. Record p75 values by template,
not only the homepage.

### P2 — canonical and structured-data coverage is good, but validation should be automated

The main indexable templates expose canonical URLs and use BreadcrumbList,
ItemList, FAQPage, Event, SportsTeam, and venue schema where appropriate. The
venue route derives sections from venue data, which is a good defense against
generic stadium content.

Add a CI check that fetches representative rendered HTML and asserts:

- exactly one canonical URL;
- canonical matches the requested normalized URL;
- JSON-LD parses successfully;
- no `AggregateOffer`/price schema appears on routes whose price data is not
  currently supported;
- FAQ questions match visible FAQ content;
- every sitemap URL returns 200 or a deliberate, documented status.

### P2 — mobile/accessibility review is still pending

The route source uses responsive Tailwind layouts and the live pages expose a
viewport tag, but this audit did not run a device emulator or visual regression
suite. Test the long venue, team, and World Cup pages at 320px, 375px, and
390px widths. Pay special attention to horizontal event cards, tables, pricing
labels that are now “TBA,” and the newsletter form.

## Internal linking and orphan assessment

Static source review shows a sensible cluster graph:

- home → venues, cities/categories, blogs, and search;
- `/venues` → venue pages; each venue → its city and related venues;
- `/tickets` → city/category pages; qualifying combo pages link below their
  city/category parents;
- `/teams` → team pages;
- World Cup hub → stadium guides;
- blog pages → related posts and product hubs.

No obvious orphan family was found in source. This is not a substitute for a
full rendered crawl. Run a crawler from the homepage and compare its URL set to
the sitemap; report URLs that are sitemap-only, discovered-only, or blocked.

## Sitemap and robots checks

- `/robots.txt`: returns 200; allows `/`; disallows private routes, `/api/`, and
  affiliate redirect paths; references the XML sitemap.
- `/sitemap.xml`: returns 200; 741 unique URLs; no duplicate `<loc>` values.
- Invalid public path `/does-not-exist`: 404.
- Invalid private event path `/event/foo`: 200 client shell — remediation above.

## Recommended order for the next seven days

1. Remove unsupported price/alert/comparison claims from all public surfaces and
   redeploy.
2. Add corpus-wide claim tests and private-route `noindex`/soft-404 handling.
3. Update sitemap revision stamps and the SEO brief's inventory count.
4. Measure field CWV and run a rendered 741-URL crawl.
5. Only then expand programmatic templates; use the plan in
   `programmatic-expansion-week-2026-12-28.md`.

## Sources

- [TicketScan live homepage](https://www.ticketscan.io/)
- [TicketScan live FAQ](https://www.ticketscan.io/faq)
- [TicketScan live sitemap](https://www.ticketscan.io/sitemap.xml)
- [TicketScan live robots.txt](https://www.ticketscan.io/robots.txt)
- [Google Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)
- [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google guidance for generative AI search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
