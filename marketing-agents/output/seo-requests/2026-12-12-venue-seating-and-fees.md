# SEO request — venue seating and all-in ticket fees

## Opportunity

Build content around two related intents:

1. `[venue] seating chart`, `[venue] seat views`, and `[venue] sections`
2. `ticket fees`, `all-in ticket price`, and `how to compare ticket totals`

## Evidence

- TicketScan's live venue pages already contain venue-specific capacities, seating sections, FAQs, and event links.
- A manual search surfaced SeatGeek's MetLife Stadium seating-chart page for venue intent.
- SeatGeek and StubHub both maintain prominent fee/all-in-pricing explainers.

## Guardrails

- Use verified venue facts already present in `web/src/data/venues.ts` and stadium data.
- Explain general fee comparison only; do not claim TicketScan has current price history, price alerts, or buy timing recommendations.
- Treat the linked seller as the source of truth for inventory, mandatory fees, delivery, and checkout total.

