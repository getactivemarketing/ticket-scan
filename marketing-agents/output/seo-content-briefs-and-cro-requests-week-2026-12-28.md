# SEO content briefs and CRO requests — 2026-12-28

These briefs are safe for the current product status. They do not ask the
Content Agent to publish price history, price-drop alerts, buy/wait calls, or
TicketScan-derived pricing statistics.

## New content briefs for Agent 1

### Brief 1 — How to read a stadium seating guide

- **Intent:** informational; “how do I choose a stadium seat?”
- **Suggested title:** How to Read a Stadium Seating Guide Before You Buy
- **Answer paragraph:** explain that section names, pitch/field orientation,
  sightlines, entry gates, and seller-view photos matter more than a generic
  “best section” label.
- **Original value:** annotated examples from 3 existing TicketScan venue
  guides, with the venue’s actual section names and access constraints.
- **Internal links:** `/venues`, three relevant venue pages, FAQ, and
  `/how-it-works`.
- **CTA:** “Open a venue guide” / “Save an event to revisit.”
- **Do not say:** that TicketScan knows the cheapest section or predicts the
  best time to buy.

### Brief 2 — Onsale vs presale dates

- **Intent:** “what is a presale?” / “when do concert tickets go on sale?”
- **Suggested title:** Onsale vs Presale Tickets: What the Dates Mean
- **Original value:** a plain-language timeline using real, currently listed
  onsale fields and examples of artist/team/venue presale types.
- **Required facts:** distinguish announcement, presale, public onsale, and
  seller checkout; state that times and inventory can change.
- **Internal links:** `/onsales`, `/tickets`, `/faq`, relevant city/category
  pages.
- **CTA:** “Check the onsale calendar.”

### Brief 3 — Comparing ticket listings responsibly

- **Intent:** “how do I compare ticket sites?”
- **Suggested title:** How to Compare Ticket Listings Before Checkout
- **Original value:** a checklist for same event/date, section/row, ticket
  quantity, delivery method, buyer protection, and final all-in total.
- **Sources:** link to seller policies and make clear that the seller is the
  source of truth for live availability and fees.
- **CTA:** “Review available seller links.”
- **Do not say:** TicketScan tracks price history, measures platform spreads,
  or sends price-drop alerts.

### Brief 4 — Historical World Cup host-stadium archive

- **Intent:** “where were the 2026 World Cup matches played?”
- **Suggested title:** 2026 World Cup Host Stadiums: A Venue-by-Venue Archive
- **Original value:** verified capacity, seating/access notes, match history,
  and transport lessons for future tournament travel.
- **Required treatment:** visible “historical archive” label; no current resale
  prices or live-match CTAs.
- **Internal links:** World Cup hub, all host venue pages, relevant venue guides.

## CRO requests for Agent 6

### P0 — remove unsupported conversion promises

Audit homepage, `/how-it-works`, World Cup pages, blog cards, newsletter copy,
and metadata for price alerts, target prices, price history, “never overpay,” and
measured comparison claims. Replace with “find events,” “review seller links,”
“check onsale dates,” and “save to revisit.”

### P1 — clarify the live product in the hero

Recommended homepage subhead:

> Search upcoming events, review available seller links, browse venue guides,
> and check onsale and presale dates in one place.

Primary CTA: `Search events` → `/dashboard`.
Secondary CTA: `Browse venue guides` → `/venues`.

### P1 — make the seller handoff explicit

Near every seller link, add: “TicketScan does not sell tickets. Availability,
fees, delivery, and final checkout total are confirmed on the seller site.”
This reduces confusion and supports AI/search extraction of the actual product.

### P1 — archive the World Cup funnel

Replace current-commerce CTAs with `Explore the 2026 archive` and
`Browse host-stadium guides`. Remove signup language that implies a future World
Cup alert or target-price workflow.

### P2 — instrument the useful funnel

Track: search started, event result opened, seller link clicked, venue guide
opened, onsale calendar opened, watchlist save, newsletter signup, and exit after
seller handoff. Break out mobile/desktop and route family. Do not optimize on
claims or events the product cannot currently support.
