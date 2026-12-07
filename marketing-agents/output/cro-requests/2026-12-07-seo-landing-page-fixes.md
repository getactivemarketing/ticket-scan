# SEO → CRO Agent requests — 2026-12-07

## P0: stale-claim cleanup across shared conversion surfaces

Update homepage, venue index, compare, how-it-works, World Cup hub, footer, and
newsletter modules so the user promise is: find events, check onsale/presale
dates, review venue information, save events, and open current seller links.
Remove price-drop alerts, target-price language, price-history/chart language,
buy/wait/hold calls, “never overpay,” and TicketScan-derived price claims.

## P1: replace risky CTA labels

- “Compare Prices” → “Review Listings” or “Find Seller Options.”
- “Get Price Alerts” → “Get Onsale Updates” only where the underlying feature
  is actually implemented and accurately described.
- “Track ticket prices” → “Save events to your watchlist.”
- “Find the best deal” → “Review current availability and final checkout total.”

## P1: World Cup archive conversion path

Change the hero and primary CTA to “Explore host stadium guides.” Add a visible
“Tournament ended July 19, 2026” archive label. Keep venue facts and seating
guides useful; do not send users into a dead price-alert flow.

## Acceptance criteria

- Rendered copy and metadata pass `PRODUCT-STATUS.md` forbidden-claim checks.
- Shared footer/newsletter copy is safe on every route.
- Every primary CTA lands on an existing route with a truthful next step.
- No stale price-related JSON-LD remains on public pages.
- `/faq` and `/how-it-works` describe the same product capabilities.
- Add a regression test for homepage, venues, compare, how-it-works, World Cup,
  shared footer, and data-backed descriptions.
