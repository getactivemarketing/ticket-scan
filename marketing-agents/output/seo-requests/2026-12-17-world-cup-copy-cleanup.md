# Content request — World Cup source-copy cleanup

## Priority

High. `web/src/data/worldcup.ts` still contains unsupported public-copy
language even though the current World Cup venue route strips many affected
sentences before rendering. That route-level scrub is a useful safety net, not
a durable content strategy.

## Required changes

- Remove TicketScan price-alert and price-history promises.
- Remove claims that TicketScan compares live prices or reports cross-platform
  price spreads.
- Remove unsupported resale-price statistics and “pricing-floor/ceiling”
  analysis unless it is independently sourced, clearly historical, and framed
  as general context rather than TicketScan data.
- Keep verified venue facts, seating sections, capacities, match dates, transit
  guidance, onsale/presale timing, and general buyer advice.
- Because the 2026 tournament dates are now past relative to the current date,
  convert sales CTAs and future-tense match language to an archival/reference
  treatment, or recommend which pages should be noindexed/redirected if their
  remaining content is too thin to be useful.
- Review the Ticketmaster-vs-SeatGeek blog post so “compare prices” reads as
  general buyer advice about checking all-in totals, not a claim that TicketScan
  currently supplies live price comparison.

## Acceptance check

After the proposal is approved and implemented, rerun the World Cup copy tests,
render one host-venue page, inspect its metadata and JSON-LD, and confirm that
no restricted product claim appears in visible HTML or structured data.
