# SEO Handoffs — 2026-12-14

## Content Agent briefs

### Brief 1: Venue answer blocks

Create sourced refresh proposals for 10 high-intent venue pages. Each proposal should add one venue-specific answer paragraph, one capacity/source note, three named section/access facts, one truthful event-feed state, and two related internal links. Use only verified venue/team sources and the current API output. Do not add price history, price alerts, buy/wait/hold calls, or TicketScan price statistics.

Suggested first set: Madison Square Garden, MetLife Stadium, SoFi Stadium, Wrigley Field, Fenway Park, Chase Center, TD Garden, Allegiant Stadium, Mercedes-Benz Stadium, and NRG Stadium.

### Brief 2: Ticket-buying explainer

Draft a general guide titled “How to Compare Ticket Fees Before You Buy.” Explain list price vs all-in total, delivery method, section/row, seller protections, and speculative listings. Keep all advice general and source external fee/policy claims. The CTA should be “review the linked seller page,” not a TicketScan price-alert or buy-signal promise.

### Brief 3: World Cup venue logistics

Refresh the World Cup hub and two venue pages with verified stadium location, access, match schedule, and official ticketing/resale cautions. Include a short answer paragraph and FAQ. Treat dates and tournament status as time-sensitive; include a last-verified date.

## CRO Agent requests

1. Replace comparison/price-oriented hero copy on `/how-it-works` and `/compare` with accurate discovery + seller-review language.
2. Make the primary CTA on venue/city/category pages “View current availability” or “Save event”; remove any CTA that implies price tracking or price-drop alerts.
3. Add visible seller-source disclosure beside outbound links, including the reminder that the seller page controls inventory, fees, and checkout total.
4. Instrument `signup`, `watchlist_add`, `favorite_add`, `outbound_seller_click`, and `newsletter_subscribe` events. The handoff notes that GTM loads but these events are not currently pushed.
5. Add a mobile QA pass for the 10-venue content pilot, especially event rows, long venue names, seller links, and section maps.

## Acceptance criteria

- No public copy or JSON-LD makes unavailable price-history, price-alert, buy/wait/hold, or TicketScan price-statistic claims.
- Every new page has a unique answer paragraph grounded in verified facts.
- Every CTA names the action the product actually supports.
- Source/freshness notes are visible where facts can change.
- Proposals are written under `marketing-agents/output/content/refresh-proposals/`; do not edit `web/src` directly from this handoff.

