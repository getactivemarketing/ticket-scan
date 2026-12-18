# SEO request — redeploy World Cup copy safety fix

## Priority

High. The live `/world-cup-2026` page is serving an older frontend build that
still promises TicketScan price comparisons, price alerts, and price tracking.
Those claims are prohibited by the current product status. The repository
source is already safer and its copy-safety test passes; the production issue
is deployment drift.

## Evidence

- Live page: `/world-cup-2026` renders “Why Compare World Cup Ticket Prices?”,
  “Price Alerts,” and “track ticket prices” copy.
- Repository route: `web/src/app/world-cup-2026/page.tsx` contains the
  corrected archival wording and no offer block in its `SportsEvent` JSON-LD.
- Local test: `world-cup-copy.test.mjs` passes.
- The venue data file still contains stale price-alert and resale-price copy;
  keep the route guard until that source cleanup is completed.

## Requested action

1. Deploy the current frontend source to Vercel through the normal approved
   main-branch workflow.
2. After deployment, fetch the World Cup hub and all 16 host-venue URLs.
3. Confirm restricted phrases are absent from visible HTML, metadata, and
   JSON-LD.
4. Remove or rewrite the stale `worldcup.ts` source copy in a separate,
   reviewed content change; preserve verified venue facts, sections,
   capacities, dates, and general ticket-buying advice.

Do not add price data or price-alert CTAs as part of this request.
