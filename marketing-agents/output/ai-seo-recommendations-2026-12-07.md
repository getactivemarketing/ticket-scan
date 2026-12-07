# AI-search optimization recommendations — 2026-12-07

## Current assessment

Search visibility is strongest for branded and venue-guide queries. A live web
search surfaced TicketScan pages for FAQ, venue, how-it-works, and World Cup
queries, but also exposed stale “price alerts,” “never overpay,” and price-
comparison language. That contradiction is likely to reduce citation trust.

The requested differentiator “price history” is not available under the current
product-status rules. AI-facing copy must instead lead with event discovery,
onsale/presale timing, venue facts, watchlists, and links to current sellers.

## Specific content changes

### 1. Add quotable answer blocks

At the top of `/faq`, `/how-it-works`, `/tickets`, `/venues`, and the World Cup
archive, add a 40–70 word answer paragraph with one clear subject and no hype.
Example:

> TicketScan is a free event-discovery tool. It helps fans find concerts,
> sports, and theater events, check onsale and presale dates, review venue
> seating information, save events to a watchlist, and open the seller page to
> confirm current availability and the final checkout total.

Use the same factual definition consistently, then add page-specific details.

### 2. Structure FAQs for extraction

Keep visible question/answer pairs, one answer per question, with the answer in
the first sentence. Add questions that are true today:

- What does TicketScan do?
- Does TicketScan sell tickets?
- Where do I confirm availability and fees?
- How do onsale and presale dates work?
- What can I save to a watchlist?
- How do venue guides help choose a section?

Retain FAQPage JSON-LD only when the same answers are visible on the page.

### 3. Create entity-first venue blocks

Every venue page should make these facts easy to quote: official venue name,
city/state, capacity, teams/artists associated with it, named seating sections,
access/transit note, next verified onsale/presale date, and the source date for
capacity research. Avoid estimates presented as current prices.

### 4. Add “source and freshness” labels

Use small visible labels such as “Event schedule: Ticketmaster feed” and
“Venue facts researched: YYYY-MM-DD.” This helps AI systems distinguish first-
party facts from general advice and reduces ambiguity around volatile seller
inventory.

### 5. Fix entity and brand consistency

Use “TicketScan” consistently in visible copy, metadata, and Organization/WebSite
schema. Link brand profiles only when verified. Add About/Contact author or
editorial ownership information to blog guides that make buying recommendations.

## AI citation checklist

- One direct answer near the top of each informational page.
- H2/H3 questions matching natural-language searches.
- Short paragraphs, lists, tables, and explicit definitions.
- Current dates on onsale information and research dates on venue facts.
- No unsupported “best,” “cheapest,” “all platforms,” or “never overpay” claims.
- No TicketScan-derived price history, alerts, recommendations, or statistics
  while product status is down.
- Internal links from every answer page to one hub and one specific guide.
- Schema is a representation of visible content, not a second marketing layer.

## Measurement

Track branded vs non-branded impressions in Search Console, citations found in
manual ChatGPT/Perplexity/Google AI Overview checks, and the number of pages
with consistent answer blocks. Do not use a single assistant response as a
ranking metric; record query, date, location, answer presence, cited URL, and
whether the citation quoted a current claim.
