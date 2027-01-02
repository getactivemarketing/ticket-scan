# Refresh proposal: SoFi Stadium

**Page:** `sofi-stadium` in `web/src/data/stadiums/nfl.ts`  
**Rendered page:** `/venues/sofi-stadium`

**Reason:** The guide is timely for the 2027 NFL postseason, but its description currently ends with an unavailable TicketScan tracking claim. The page can answer a more useful, venue-specific question: which seating and entry details should fans verify before a Rams, Chargers, playoff, or Super Bowl event? This proposal keeps the verified capacity and existing section map unchanged.

## Description

**Exact current text:**

> SoFi Stadium seats 70,000 for Los Angeles Rams and Los Angeles Chargers games and expands past 100,000 for a Super Bowl or an Olympic ceremony. It opened in 2020 in the Hollywood Park district of Inglewood under a translucent ETFE canopy that is open along the sides, and the Infinity Screen video board hangs in a ring over the field. Lower-level sections carry a C prefix. The LA Metro K Line stops at Downtown Inglewood, about a ten-minute walk. TicketScan tracks SoFi Stadium onsales and presale windows.

**Proposed replacement:**

> SoFi Stadium seats 70,000 for Los Angeles Rams and Los Angeles Chargers games and expands past 100,000 for a Super Bowl or an Olympic ceremony. It opened in 2020 in the Hollywood Park district of Inglewood under a translucent ETFE canopy that is open along the sides, and the Infinity Screen video board hangs in a ring over the field. Lower-level sections carry a C prefix, while the venue publishes event-specific seating charts for football and other configurations. Downtown Inglewood is served by the LA Metro K Line, and the stadium advises guests to check the current event information before traveling. TicketScan surfaces SoFi Stadium events and available onsale or presale information; confirm the event-specific map, seller, delivery method, and entry rules before checkout.

## FAQ addition

**Current text:** The page has one FAQ explaining the C-Level numbering but does not explain that seating charts and entry rules can vary by event.

**Exact proposed addition:**

> **Question:** Does SoFi Stadium use the same seating chart for every event?  
> **Answer:** Not necessarily. SoFi Stadium publishes seating charts for specific event configurations. Check the chart attached to your event because the field, stage, sections, and available areas can change between football, concerts, and special events.

> **Question:** What is SoFi Stadium's bag policy?  
> **Answer:** SoFi Stadium is generally a clear-bag venue. Permitted clear plastic, vinyl, or PVC bags cannot exceed 12 by 6 by 12 inches; a one-gallon clear freezer bag or a small clutch no larger than 4.5 by 6.5 inches is also permitted. Policies can vary by event, so check the stadium's current event instructions before leaving home.

> **Question:** When is Super Bowl LXI at SoFi Stadium?  
> **Answer:** The NFL lists Super Bowl LXI for Sunday, February 14, 2027, at SoFi Stadium in Inglewood. The NFL's game-day guide lists a 3:30 p.m. Pacific kickoff and says a game ticket is required for entry to the game-day experience; verify current event instructions before traveling.

## Fact sources

- [SoFi Stadium seating charts](https://www.sofistadium.com/home/style-guide/seating) — event-specific seating-chart resource.
- [SoFi Stadium policies](https://www.sofistadium.com/guest-services/stadium-policies) — clear-bag dimensions and event-variation notice.
- [SoFi Stadium A–Z guide](https://www.sofistadium.com/a-z-guide) — screening, bag policy, and ticket-seller-risk guidance.
- [NFL Super Bowl LXI game-day guide](https://www.nfl.com/super-bowl/event-info/gameday-guide) — February 14, 2027 date, location, kickoff, and entry guidance.
- [NFL 2026–27 important dates](https://www.nfl.com/news/2026-27-national-football-league-important-dates) — Wild Card Weekend, conference championship, and Super Bowl dates.

## Editorial notes

- Do not change `capacity: 70000` or the existing `sections` array.
- Do not add prices, price ranges, price trends, alerts, price history, or buy/wait recommendations.
- Remove the claim that TicketScan tracks onsales; limit TicketScan wording to event discovery and available onsale/presale information.
- Keep the Super Bowl FAQ date-specific but tell readers to verify current event instructions, because policies and event operations can change.
- Recheck the official stadium and NFL pages before applying the proposal.
