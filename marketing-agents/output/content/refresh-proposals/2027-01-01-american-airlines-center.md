# Refresh proposal: American Airlines Center

**Page:** `american-airlines-center` in `web/src/data/venues.ts`  
**Rendered page:** `/venues/american-airlines-center`

**Reason:** The guide's description includes an unsupported claim about which upper-level seats are “most affordable” and ends with a TicketScan tracking claim that is not currently available. The venue publishes separate basketball, hockey, and concert seating maps, plus current security-screening guidance. This proposal keeps the verified capacity and existing section data unchanged.

## Description

**Exact current text:**

> Home of both the Mavericks (NBA) and Stars (NHL), the arena hosts over 200 events per year across basketball, hockey, concerts, UFC, and family shows in the Victory Park neighborhood just north of downtown. The lower-bowl 100-level sections wrap the ice and court from 101 through 124, while the Platinum Club level offers premium box seating with private lounges and in-seat service. Upper Mezzanine sections 301 through 330 are consistently among the most affordable playoff-atmosphere seats in either league. TicketScan tracks when tickets for American Airlines Center events go on sale, including presale windows that open before the public onsale.

**Proposed replacement:**

> Home of both the Mavericks (NBA) and Stars (NHL), American Airlines Center hosts basketball, hockey, concerts, UFC, and family shows in Victory Park just north of downtown. The lower bowl uses sections 101 through 124, while the venue's Platinum Level includes premium suites and club areas. The official venue publishes separate seating maps for basketball, hockey, and concerts, so section names and sightlines can change with the event setup. TicketScan surfaces American Airlines Center events and available onsale or presale information; confirm the event-specific map, delivery method, and seller terms before checkout.

## FAQ addition

**Current text:** No FAQ entry explains that American Airlines Center uses different maps for basketball, hockey, and concerts or that entry screening applies across event types.

**Exact proposed addition:**

> **Question:** Does American Airlines Center use the same seating map for every event?  
> **Answer:** No. The venue publishes separate basketball, hockey, and general concert seating maps. Check the map attached to your event because the floor, stage, ice, and section layout can change by configuration.

> **Question:** What should I expect when entering American Airlines Center?  
> **Answer:** The venue requires guests at Mavericks and Stars games, concerts, and other events to pass through walk-through magnetometers. American Airlines Center encourages guests to arrive early so screening does not make them late to the event. Check the venue's current FAQ for prohibited-item and event-specific instructions.

## Fact sources

- [American Airlines Center seating maps](https://www.americanairlinescenter.com/home/seating-maps) — separate general concert, basketball, and hockey maps.
- [American Airlines Center arena FAQ](https://www.americanairlinescenter.com/plan-your-visit/arena-faq) — event-specific seating levels, general-admission guidance, authorized seller information, and security screening.
- [American Airlines Center events](https://www.americanairlinescenter.com/events) — current event listings and event-type filters.

## Editorial notes

- Do not change `capacity: 19200` or the existing `sections` array.
- Do not add prices, price ranges, price trends, alerts, price history, or buy/wait recommendations.
- Remove the claim that sections 301–330 are consistently the most affordable; the venue's official maps do not establish a universal value ranking.
- Keep TicketScan wording limited to event discovery and available onsale/presale information.
- Recheck the official venue pages before applying because maps, entry rules, and event details can change.
