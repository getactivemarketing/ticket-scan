# Comparison Page Spec: TicketScan vs SeatGeek

**Proposed path:** `/compare/ticketscan-vs-seatgeek`  
**Audience:** Fans deciding whether they need event/venue research or a marketplace checkout.  
**Owner:** Content Agent; Engineering review required for links and measurement.

## Search Intent

Answer: “What is the difference between TicketScan and SeatGeek, and which tool fits my stage of the ticket-buying journey?”

## Page Angle

**Research first, checkout second.** TicketScan helps users find events, save them, understand venues, and check onsale/presale timing. SeatGeek provides event inventory, ticket evaluation tools, and marketplace checkout.

## Required Comparison Table

| Capability | TicketScan | SeatGeek |
|---|---|---|
| Event discovery | Yes | Yes |
| Save/revisit events | Yes | Verify current event-specific behavior before publishing |
| Onsale/presale information | Yes | Not the primary positioning |
| Venue seating/access guides | Yes, for covered venues | Seat maps and eligible view photos on listings |
| Buy tickets directly | No; links outward | Yes, marketplace/primary checkout depending on event |
| All-in fee display | Seller-dependent; verify at linked checkout | Mandatory fees shown up front; taxes/shipping/optional items may vary |
| Buyer protection/delivery | No; seller handles transaction | Buyer Guarantee and delivery support for qualifying purchases |
| Deal/seat evaluation | No current price-intelligence claim | Deal Score and seat tools where available |
| AI/conversational search | Not currently claimed | Ask SeatGeek announced in 2026 |
| Price history/alerts | Currently unavailable; omit from public copy | Do not compare unsupported capabilities |

## Recommended Structure

1. One-paragraph answer distinguishing research from marketplace checkout.
2. Side-by-side table above.
3. “Use TicketScan when…”: researching an event, checking onsale/presale timing, understanding a venue, and saving an event.
4. “Use SeatGeek when…”: ready to inspect inventory, use seat/deal tools, and purchase through a marketplace.
5. Fee and buyer-protection section linking to current SeatGeek support pages.
6. Neutral buyer checklist: confirm event/date, section/row, delivery method, mandatory fees, taxes, and final total.
7. Venue-guide CTA and seller handoff.
8. FAQ with a last-reviewed date.

## Claims Guardrails

- Do not say TicketScan has live price comparison, price history, price-drop alerts, target-price alerts, or buy/wait recommendations.
- Do not say TicketScan is cheaper than SeatGeek or that either platform always has the lowest price.
- State that availability and final checkout terms are controlled by the seller/marketplace.
- Link directly to SeatGeek’s official fee and product-support pages; review the copy before publishing.

## Measurement Acceptance Criteria

- Pageview event fires.
- Venue-guide CTA and outbound-seller clicks are distinguishable.
- UTM source/medium/campaign persists through the page visit and outbound click.
- No email addresses, JWTs, target prices, raw API responses, or unsupported price fields are sent to GTM.
