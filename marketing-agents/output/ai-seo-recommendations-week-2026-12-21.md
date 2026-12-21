# AI search optimization recommendations — 2026-12-21

## What was verified

Public search surfaced TicketScan for branded/site-restricted queries, including the homepage, `/how-it-works`, `/faq`, `/compare` and World Cup content. That proves crawlability and some retrieval, not broad ChatGPT, Perplexity or Google AI Overview visibility. No authenticated Search Console or third-party AI visibility dataset was available, so unbranded citation share is **not measured**.

The public snippets also expose stale positioning: the homepage and how-it-works result describe multi-platform comparison and “never overpay,” while the current product-status file says price tracking/comparison claims are not valid. This is a trust and citation risk: an AI system can quote a claim that the product cannot currently support.

## Highest-value changes

1. **Make one canonical, quotable product answer.** Add a 40–70 word paragraph near the top of the homepage and FAQ: TicketScan helps people find live events, venue guides, onsale/presale dates and seller links; TicketScan is not the seller; the linked seller is the source of truth for current inventory, fees and checkout total.
2. **Use question-led headings with direct answers.** Recommended FAQ questions: “What does TicketScan do?”, “Where do I confirm the final ticket total?”, “How do onsale and presale dates work?”, “How do I use a venue seating guide?”, and “What should I compare before buying?” Keep each answer self-contained and factual.
3. **Add visible provenance.** For capacity, seating sections, team identity and onsale times, show “Source” / “Updated” notes where the project has a verified source. Do not manufacture a timestamp for live inventory.
4. **Align structured data with visible text.** FAQPage, BreadcrumbList, Organization, WebSite and event/list schemas should only describe content visible on the page. Remove or rewrite schema that implies price history, price alerts, or cross-platform price comparison.
5. **Create compact answer blocks on programmatic pages.** A venue page should answer “What is the capacity?”, “What sections are named?”, “Where is it?”, and “What events are listed?” A team page should answer “Where does the team play?”, “What league is it in?”, and “What upcoming dates are shown?”
6. **Give AI crawlers a coherent site graph.** Link homepage → hubs → entity pages → city/venue/category/onsale pages. Add `/compare` to the sitemap only if it is intentionally indexable and accurate.
7. **Measure rather than assume.** In Search Console, track branded vs non-branded queries, page families, clicks/impressions and any generative-AI performance reporting available to the property. Record monthly prompt checks for a fixed set of queries; label them observational, not statistically representative.

## Query-to-page map

| User question | Best target | Required answer block |
|---|---|---|
| Where can I find events in a city? | `/tickets/{city}` | Current categories, venues, date/schedule links, seller-link explanation. |
| What is the seating layout/capacity of a venue? | `/venues/{slug}` | Capacity, named sections, access tips, source/update note. |
| Where does `{team}` play and what is its schedule? | `/teams/{slug}` | Verified home venue, city, next listed events, onsale details. |
| When do tickets go on sale? | `/onsales` and relevant event page | Onsale/presale date, timezone, seller link, what may change. |
| What should I check before buying? | `/faq` or a blog guide | All-in total, fees, seller protection, exact date/section, delivery method. |
| How does TicketScan work? | `/how-it-works` | Search, save, inspect onsale details, follow seller link; no unsupported price promise. |

## Content rules for AI citation safety

- Prefer short, declarative answer paragraphs followed by supporting detail.
- Name the entity, city, date and source instead of relying on pronouns or generic “this venue” copy.
- Put key facts in HTML text, not only client-rendered charts or interactive controls.
- Keep event availability language time-bounded: “The page currently lists…” and link to the seller for checkout truth.
- Do not publish TicketScan-derived prices, trends, alerts, “buy now” calls or claims of comparing all major platforms until Product Status is cleared.
- Retire or rewrite old blog articles whose title, excerpt, visible body or schema depends on unavailable price data.

## Official guidance used

Google’s current guidance says generative-AI search uses the same core Search systems, requires crawlable/indexable pages, and rewards useful, accurate, well-organized original content; it does not require a special “AI schema.” See:

- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/fundamentals/using-gen-ai-content/
- https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality
