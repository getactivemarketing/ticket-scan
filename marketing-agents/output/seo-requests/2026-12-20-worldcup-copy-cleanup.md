# Content request — World Cup source-copy cleanup

## Why this is needed

The 2026 World Cup is complete, and product status says TicketScan must not
claim price tracking, price history, price alerts, buy/wait signals, or
TicketScan-derived pricing statistics. `web/src/data/worldcup.ts` still
contains those claims in descriptions, FAQs, and section pricing copy. The
live route currently suppresses some unsupported copy, but leaving it in the
source is brittle and risks future exposure through another component or
search snippet.

## Requested work

- Remove TicketScan price-alert CTAs and claims that TicketScan compares live
  prices or shows cross-platform price spreads.
- Remove unsupported resale-price statistics and estimated section price
  ranges unless they can be independently sourced and are clearly framed as
  general historical context, not TicketScan data.
- Rewrite future-tense World Cup sales language as completed-event/reference
  language.
- Preserve verified venue facts, capacities, seating sections, access tips,
  match results/schedule facts, and general advice to verify the seller's
  final checkout total.
- Run the existing World Cup copy-safety tests before proposing publication.

## Scope

Primary file: `web/src/data/worldcup.ts`.

Do not edit the file as part of the daily SEO audit. Submit a reviewed,
sourced proposal through the normal content-refresh workflow, then deploy only
after the copy-safety and page tests pass.

