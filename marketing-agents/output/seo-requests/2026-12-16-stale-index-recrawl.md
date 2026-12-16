# SEO Request — stale World Cup snippets

Google's public results still show older TicketScan snippets for World Cup
host-venue pages containing price-alert, price-tracking, and estimated-pricing
language. The current deployed HTML for the checked pages no longer contains
those claims, so this is a recrawl/index-refresh request rather than a request
to add copy.

## Requested action

1. In Google Search Console, inspect these URLs and request indexing:
   - `/world-cup-2026/estadio-akron`
   - `/world-cup-2026/estadio-azteca`
   - `/world-cup-2026/metlife-stadium`
2. Check the URL Inspection rendered HTML and the Pages report for stale cache,
   noindex, or canonical mismatches.
3. Repeat for the highest-impression venue pages if stale snippets persist.

## Guardrail

Do not restore price alerts, price history, price trends, buy/wait calls, or
TicketScan-derived pricing claims while refreshing these pages. Current live
copy is aligned with the product-status rules.

