# Refresh proposal: Mortgage Matchup Center venue guide

**Page:** `/venues/footprint-center`  
**File:** `web/src/data/venues.ts`  
**Field:** `venues['footprint-center'].description`  
**Reason:** The current paragraph ends with an unavailable TicketScan tracking claim. The venue name and event-discovery value are still useful, but the copy should point readers to current event listings and seller terms instead.

## Exact current text

> The downtown Phoenix arena that opened in 1992 as America West Arena has changed names more than almost any building in the NBA: US Airways Center, Talking Stick Resort Arena, Phoenix Suns Arena, Footprint Center, PHX Arena, and since October 2025 the Mortgage Matchup Center, under a naming agreement with United Wholesale Mortgage. Tickets and listings still surface under several of those names, so it is worth searching the older ones too. The Suns and the Mercury both play here, and a renovation completed in 2020 substantially rebuilt the concourses, entrances and seating areas of what had become one of the league's older arenas. Seating runs from the lower bowl through club and suite levels to the upper bowl. The arena sits in the middle of downtown Phoenix within walking distance of Chase Field, and Valley Metro light rail stops a block away on Jefferson and Washington streets. TicketScan tracks when tickets for Mortgage Matchup Center events go on sale, including presale windows that open before the public onsale.

## Exact replacement text

> The downtown Phoenix arena opened in 1992 as America West Arena and is now called Mortgage Matchup Center. Older event pages may still use Footprint Center, PHX Arena, Phoenix Suns Arena, or another former name, so include those names when checking an event listing. The Phoenix Suns and Phoenix Mercury play here, and the building sits next to the downtown sports district near Chase Field. Use the event-specific seat map for the layout, then confirm the current delivery, entry, and seller terms before checkout. TicketScan's event page is a starting point for finding the event and available seller links; the seller's page controls the purchase details.

## Optional FAQ insertion

Add this `faqs` entry after the existing `keywords` field:

```ts
faqs: [
  {
    question: 'What is Mortgage Matchup Center called on older ticket listings?',
    answer: 'Older listings may use Footprint Center, PHX Arena, Phoenix Suns Arena, Talking Stick Resort Arena, US Airways Center, or America West Arena. The current name is Mortgage Matchup Center, so searching the former names can help you find older event pages.',
  },
],
```

## Sources for new or corrected facts

- [Phoenix Suns announcement of the Mortgage Matchup Center naming agreement](https://www.nba.com/suns/news/phoenix-suns-and-phoenix-mercury-announce-landmark-naming-rights-partnership-with-mortgage-matchup-ushering-in-new-era-in-sports-and-entertainment-at-mortgage-matchup-center) — current name, naming date, home teams, and arena history.
- [Ticketmaster venue page](https://www.ticketmaster.com/venue/205079) — current venue name, address, event listings, and the fact that older Footprint Center URLs resolve to the same venue.
- [Ticketmaster venue information](https://www.ticketmaster.com/mortgage-matchup-center-tickets-phoenix/venue/205079?language=en-us) — current event and entry-information context.

**Do not change:** capacity, section data, venue ID, or any event-feed logic in this proposal.
