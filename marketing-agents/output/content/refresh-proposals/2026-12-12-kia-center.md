# Refresh proposal: Kia Center

**Page:** `kia-center` in `web/src/data/venues.ts`  
**Rendered page:** `/venues/kia-center`  
**Reason:** The guide's description ends with an unavailable TicketScan tracking claim. The official Kia Center publishes separate seating maps and states in its production guide that floor plans and seat counts vary by event. Replace the capability wording and add an event-specific seating FAQ. Leave the capacity and existing section map unchanged.

## Description

**Current text:**

> The 20,000-seat home of the Orlando Magic also hosts a busy mix of arena concerts, family shows, combat sports, and special events. For Magic games, the 100 level brings you close to the court while the 200 level is usually the practical value tier; concert layouts can change the map. TicketScan tracks when tickets for Kia Center events go on sale, including presale windows that open before the public onsale.

**Proposed replacement:**

> The 20,000-seat home of the Orlando Magic also hosts a busy mix of arena concerts, family shows, combat sports, and special events. For Magic games, the 100 level brings you close to the court while the 200 level is usually the practical value tier; concert layouts can change the map. TicketScan surfaces Kia Center events and available onsale or presale information; confirm the event page and the venue's current entry rules before checkout.

## FAQ addition

**Current text:** No FAQ entry explains that the seating map can change by event.

**Proposed replacement:**

> **Question:** Does Kia Center use the same seating map for every event?  
> **Answer:** No. Kia Center publishes separate maps for Orlando Magic games, concerts, and other event types, and its production guide says event floor plans and estimated seat counts can change based on the show's requirements. Check the event-specific map before choosing a section; a concert floor plan is not automatically the same as the basketball map.

## Fact sources

- [Kia Center official seating maps](https://www.kiacenter.com/events/seating-charts) — separate Orlando Magic, concert, and Orlando Solar Bears seating maps.
- [Kia Center Production Guide, seating and floor specifications](https://www.kiacenter.com/assets/doc/Kia-Center-Production-Guide-8.0-291d6d0d0d.pdf) — event-specific floor plans and estimated seat counts that vary by production requirements.

## Editorial notes

- Do not change `capacity: 20000` or the existing `sections` array.
- Do not add prices, price ranges, price trends, alerts, price history, or buy/wait recommendations.
- Keep the product wording limited to event discovery and onsale/presale information.
- Recheck the official seating page before applying the proposal because venue maps can change with event configuration.
