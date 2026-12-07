# TicketScan SEO audit — week of 2026-12-07

## Executive summary

The site has a solid technical SEO base, but the live deployment contains
high-impact product-claim contradictions. `/faq` says TicketScan does not
currently send price-drop alerts, while the homepage, `/venues`, `/compare`,
`/how-it-works`, and the World Cup hub still promise price comparison, price
history/alerts, or “never overpay” outcomes. This is both a trust problem and a
search-quality problem: crawlers and users receive conflicting descriptions of
the product.

Do not expand the programmatic footprint until the stale copy is removed from
live pages and World Cup content is brought into line with the current product
status. The deployed sitemap is already 742 URLs, not the 78-page scope in the
weekly brief.

## Evidence and scope

- Checked: 2026-12-07.
- Live site: [ticketscan.io](https://www.ticketscan.io/).
- Live controls: [`robots.txt`](https://www.ticketscan.io/robots.txt),
  [`sitemap.xml`](https://www.ticketscan.io/sitemap.xml).
- Repository checked: `web/src/app`, `web/src/data`, `web/src/components`,
  `marketing-agents/PRODUCT-STATUS.md`, and `docs/HANDOFF.md`.
- PageSpeed Insights API returned HTTP 429 quota exceeded, so Core Web Vitals
  are not scored in this report. Run PSI from an approved account or use
  Search Console field data before making performance claims.

## Findings ranked by impact

### P0 — remove stale price claims from public pages

Live evidence:

- Homepage says users can search across major platforms, but also uses copy
  that implies price comparison and onsale notifications.
- [`/venues`](https://www.ticketscan.io/venues) says “Compare ticket prices”
  and offers “price drop alerts.”
- [`/how-it-works`](https://www.ticketscan.io/how-it-works) says “Compare
  prices,” “never overpay,” and “Get Onsale Alerts”; its body is less risky
  than the alert language, but the overall promise is inconsistent.
- [`/compare`](https://www.ticketscan.io/compare) is titled and described as a
  price-comparison page.
- [`/world-cup-2026`](https://www.ticketscan.io/world-cup-2026) still includes
  price ranges, “Price Alerts,” “Set a price alert,” and price statistics.
- [`/faq`](https://www.ticketscan.io/faq) correctly says TicketScan currently
  focuses on discovery, venue information, and onsale dates, and does not
  currently send ticket price-drop alerts.

Required action: rewrite live-facing title tags, descriptions, headings, body
copy, CTAs, schema, and email signup labels to promise event discovery,
onsale/presale timing, venue information, watchlists, and outbound seller
links only. Remove any “price history,” target-price, buy/wait/hold, “never
overpay,” or TicketScan-derived price statistic. This is a CRO and product
content fix, not an SEO-only tweak.

### P1 — World Cup content is time-stale and internally inconsistent

The World Cup hub says the tournament has ended, but still presents live ticket
pricing, alerts, active resale strategy, and future-purchase CTAs. The stadium
data also contains many historic price estimates and alert instructions. Keep
the verified facts that remain useful: host venue, capacity, seating sections,
transport/access, match schedule, and an archival note that the tournament has
ended. Change the page title/description to an archive/venue-guide intent and
remove active-sale language unless a current, verified event feed supports it.

### P1 — sitemap freshness and scale governance

The live sitemap contains 742 URLs:

| Family | URLs |
|---|---:|
| Venue pages | 243 |
| Team pages | 262 |
| City × category pages | 151 |
| City/category parents | 39 |
| World Cup | 17 |
| Blog | 23 |
| Other routes | 7 |
| **Total** | **742** |

The sitemap is valid and returns HTTP 200. Robots allows `/` and disallows
account, event, API, admin, auth, and outbound redirect paths; that is broadly
correct. Canonicals are implemented in the main programmatic route metadata.

Risk: most venue, team, city/category, and World Cup entries share broad static
last-modified stamps from September/October, despite feed-backed pages changing
on a six-hour ISR window. Keep stable lastmod for genuinely static facts, but
do not use a misleading revision date to imply a fresh event schedule. Consider
removing `lastmod` for feed sections or maintaining a real data-revision stamp.

### P1 — stale/contradictory search snippets

Search results still expose snippets such as “Compare ticket prices,” “price
alerts,” and “never overpay,” while the FAQ has already been corrected. This
will persist until the source copy, metadata, structured data, and internal
anchor text are corrected and recrawled. Request reindexing for the homepage,
`/venues`, `/compare`, `/how-it-works`, and the World Cup hub after deployment.

### P2 — programmatic thin-content risk remains controlled but needs monitoring

The code has good safeguards: teams use `noindex,follow` when thin, unresolved
IDs are omitted, combo pages are generated from a qualifying list, and venue
pages include venue-specific sections and FAQs. Maintain those gates. Add a
weekly report of indexable URLs with zero upcoming events, fewer than two
venue-specific sections, or duplicated metadata so quality is measured rather
than assumed.

### P2 — internal linking is good at hubs, uneven across templates

Primary navigation exposes Events, Onsales, Venues, Teams, Blog, and Search.
The tickets index links city and category parents; city pages link to related
venues and qualifying city×category pages; venue pages link back to their city
and related venues; World Cup pages link to stadium guides. This is a healthy
two-to-three-click path for core families.

Improve discoverability by adding explicit links from each team page to its
home venue and city guide, from each city page to its most relevant team pages,
and from blog articles to one matching hub plus one specific guide. Generate a
machine-checkable orphan report from the sitemap and internal links.

### P2 — mobile and performance evidence is incomplete

Next.js responsive classes and semantic headings are present, but no reliable
field or lab score was available: the PageSpeed API was quota-limited. Capture
mobile PSI for `/`, one venue, one team, one combo, and the World Cup hub; also
check the largest event-feed payload and font/image loading. Do not mark Core
Web Vitals as passing without those measurements.

### P3 — 404 monitoring is not evidenced in the repository

The sitemap is generated from data and route params, which reduces internal
404 risk. There is no evidence in this audit of Search Console coverage or a
weekly external broken-link crawl. Add Search Console export or a lightweight
authenticated crawl to the weekly report.

## Technical checks

- `robots.txt`: HTTP 200; sitemap declared; account/admin/API/redirect paths
  blocked; no broad block on public SEO paths.
- `sitemap.xml`: HTTP 200; 742 `<loc>` entries; no duplicate URL count found in
  the generated XML sample; includes venue, team, city/category, combo, blog,
  and World Cup families.
- Canonicals: present in source metadata for venues, teams, city/category,
  combos, blog, World Cup, hubs, FAQ, and how-it-works.
- Structured data: Organization/WebSite sitewide; BreadcrumbList on major
  routes; FAQPage on FAQ and venue templates; SportsTeam/ItemList on team
  pages; CollectionPage/ItemList on hubs. Audit every price-related schema
  block before shipping because stale `AggregateOffer` or pricing claims would
  contradict product status.
- Public status guardrails: repository tests exist for event, ticket, blog, and
  World Cup copy. Extend them to homepage, venues, compare, how-it-works,
  metadata, and all `worldcup.ts` descriptions/tips.

## 30-day priority order

1. Remove stale price/alert/overpayment claims from live source and metadata.
2. Reframe World Cup as an ended-tournament archive plus verified venue guide.
3. Add a public-copy regression test covering every route and data description.
4. Run Search Console coverage, sitemap, mobile usability, and Core Web Vitals
   checks after deployment.
5. Add orphan/duplicate-content/empty-feed thresholds to the weekly job.
6. Only then test one new programmatic template with a noindex/quality gate.
