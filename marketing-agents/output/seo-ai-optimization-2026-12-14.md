# AI Search Optimization Recommendations — 2026-12-14

## Current visibility read

A public web search for `site:ticketscan.io` returns TicketScan pages, including the homepage, FAQ, venue guides, and city/category pages. That confirms discoverability, not ChatGPT, Perplexity, or Google AI Overview citation share. No reliable first-party visibility measurement was available for those assistants.

The live FAQ is the best-aligned extraction surface: it plainly says TicketScan links users to sellers, tells users to verify the final checkout total, and says price-drop alerts are not currently sent. The homepage, `/how-it-works`, `/compare`, and legacy blog posts still contain stronger comparison/price language and should be brought into the same factual posture.

## Recommendations

### P0 — Make the answer trustworthy before making it more quotable

- Rewrite the first paragraph of the homepage, `/how-it-works`, `/compare`, and FAQ so the product promise is: find events, review seller links, browse venue facts, and check onsale/presale timing.
- Remove “price history,” buy/wait/hold calls, price-drop alerts, and unsupported “never overpay” language from visible copy, metadata, JSON-LD, and blog content.
- Keep a short limitation statement near conversion CTAs: seller pages are the source of truth for inventory, fees, delivery, and final totals.

### P1 — Use answer-first page structure

Every SEO page should have one 40–70 word answer paragraph immediately below the H1, followed by a compact fact block. Make the answer specific to the entity, not a generic template sentence.

Example venue answer pattern:

> `Madison Square Garden is a [capacity]-seat venue in New York that hosts [verified event types]. This guide covers named seating sections, access notes, upcoming events returned by TicketScan’s feed, and the onsale or presale timing supplied for each event. Review the linked seller page for current availability and the final checkout total.`

Do not fill the bracketed fields unless the data exists. Do not add a price claim to make the paragraph sound more commercial.

### P1 — Add source and freshness cues

- Add “Last checked” or “Schedule refreshed” only when it reflects a real data timestamp.
- Link venue capacity/section facts to the official venue or team source where permitted.
- Distinguish feed-derived facts from editorial advice with labels such as “TicketScan feed” and “General buying tip.”
- Keep `dateModified` aligned with actual editorial revisions; avoid changing it on every crawl.

### P1 — Improve entity and relationship markup

- Preserve `Place`, `StadiumOrArena`, `BreadcrumbList`, `ItemList`, `Event`, `Article`, and `FAQPage` only where the visible page contains the same facts.
- Add stable `@id` relationships between venue, team, city, and page URL when the relationship is verified in the data model.
- Do not emit `Offer` or numeric prices when the rendered data is missing or stale.
- Validate JSON-LD in CI and sample it with Google’s Rich Results Test after deployment.

### P2 — Build citation-friendly editorial pages

Prioritize sourced guides that answer one concrete question: venue seating/access, onsale and presale mechanics, ticket-fee vocabulary, resale safety, and World Cup venue logistics. Each should include a short answer, a fact table, source links, update date, and an FAQ with direct answers.

## Query-specific content briefs

| Query intent | Best page | Answer to make extractable |
|---|---|---|
| Where can I compare ticket listings? | `/how-it-works` | TicketScan helps find the event and links to available sellers; the seller page has current inventory and final checkout total. |
| What is the cheapest way to buy concert tickets? | Blog guide | There is no universal cheapest platform; compare the same event/section and all-in checkout total on reputable seller sites. |
| World Cup 2026 ticket tips | World Cup hub + venue pages | Explain official/resale distinctions, onsale timing, venue access, and verification steps without asserting TicketScan price data. |
| What seats are best at [venue]? | Venue page | Use the venue’s named sections, capacity, access, and sightline notes; avoid universal “best” claims. |

## Measurement

Track assistant citations manually once per month for a fixed query set, but treat Search Console impressions/clicks and referral analytics as the primary owned-site signals. Add an outbound-click event before judging whether AI-visible pages convert.

