# Refresh proposal: Barclays Center

**Page:** `barclays-center` in `web/src/data/venues.ts`  
**Rendered page:** `/venues/barclays-center`  
**Reason:** The current venue description includes an invalid TicketScan price-tracking claim and does not give visitors the venue's most consequential arrival detail: the strict bag limit. Replace the description with current, event-useful guidance. Leave the capacity and section map unchanged.

## Description

**Current text:**

> Barclays Center opened in 2012 where Atlantic and Flatbush avenues meet in Brooklyn, built above the Long Island Rail Road's Atlantic Terminal as the first piece of the Pacific Park development. SHoP Architects wrapped it in pre-weathered steel panels that have rusted to a deep brown and cantilevered the facade out over the entrance plaza to form a canopy, which gives the building a silhouette unlike any other arena in the league. The Nets and the Liberty both play here, and it carries a heavy concert and boxing calendar alongside them. Seating runs from the lower bowl through suite and club levels to the upper bowl; as at most arenas, sideline seats give the most complete view of play while baseline and corner seats trade that angle for being closer in. Transit is the building's real advantage - the Atlantic Avenue-Barclays Center station complex underneath it is among the largest in the subway system. TicketScan tracks when tickets for Barclays Center events go on sale, including presale windows that open before the public onsale.

**Proposed replacement:**

> Barclays Center is at 620 Atlantic Avenue in Brooklyn and hosts Brooklyn Nets and New York Liberty games, concerts, and other live events. Before choosing a seat, open the event-specific map: the available floor and lower- and upper-level sections can change with the event configuration. Plan to travel light. Bags larger than 10 x 6 x 2 inches are not permitted, all permitted bags are screened, and the venue does not offer bag check; guests without bags can use the express lanes. Concessions are cash-free, with cash-to-card kiosks available inside. TicketScan surfaces Barclays Center events and available onsale or presale information; confirm the event page, delivery details, seller terms, and venue rules before checkout.

**Fact sources:**

- [Barclays Center A-Z Guide](https://www.barclayscenter.com/center-info/a-z-guide) — official address, event-policy guidance, bag-check policy, cash-free concessions, and cash-to-card kiosk information.
- [Barclays Center Bag Policy](https://www.barclayscenter.com/bags-backpacks-large-bags-suit-cases) — official 10 x 6 x 2 inch limit, screening, exceptions, and express-lane guidance.
- [Barclays Center Entrances](https://www.barclayscenter.com/getting-here/entrances) — official entrance information to pair with event-specific arrival instructions.

## FAQ addition

**Current text:** No FAQ entry currently calls out the bag restriction or the absence of bag check.

**Proposed replacement:**

> **Question:** What bag can I bring to Barclays Center?  
> **Answer:** Bags larger than 10 x 6 x 2 inches are not permitted. Permitted bags are screened, and Barclays Center does not offer bag check, so leave oversized bags at home or make other arrangements before arriving. Check the venue's official policy for medical and infant-care exceptions.

**Source:** [Barclays Center official bag policy](https://www.barclayscenter.com/bags-backpacks-large-bags-suit-cases).

## Editorial notes

- Do not change `capacity: 17732` or the existing `sections` array.
- Do not add ticket prices, price ranges, price trends, alert language, or buy/wait recommendations.
- Preserve the existing event-discovery and onsale wording only in the corrected form above; TicketScan currently surfaces events and onsale/presale information but does not provide live price tracking.
