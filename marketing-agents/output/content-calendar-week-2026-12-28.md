# TicketScan Content Calendar — Week of December 28, 2026

## Editorial direction

The week moves TicketScan toward what is currently supportable: finding events, checking onsale and presale details, using venue-specific information, and making a careful final checkout decision. World Cup 2026 is now archive/reference content, not an upcoming-ticket campaign. The old calendar also contains stale 2026 promotional copy and should not be reused.

## Planned mix

- 2 new practical guides
- 2 sourced venue/event refresh proposals
- 1 evergreen conversion asset
- 1 archive cleanup pass
- 1 social repurposing package

## Priority plan

| Priority | Day | Topic | Format | Target keyword | Target page / section | Why now |
|---|---|---|---|---|---|---|
| 1 | Mon Dec 28 | The final checkout checklist for event tickets | Lead magnet + blog companion | ticket buying checklist; what to check before buying resale tickets | New blog post; newsletter CTA; `/dashboard` CTA | Immediate utility and a clean email-capture path without relying on unavailable product data. |
| 2 | Tue Dec 29 | How to prepare for a 2027 concert presale | Blog guide | concert presale tips 2027; ticket presale checklist | Blog; link from concert category pages | Presale intent is high at the start of a tour cycle. TicketScan can add local-time, venue-map, backup-section, and delivery checks. |
| 3 | Wed Dec 30 | New Year’s Eve ticket safety checklist | Short seasonal guide | New Year’s Eve event tickets checklist | Blog; city pages for New York, Los Angeles, Miami, Las Vegas | Seasonal search intent with a strong need for exact event identity, delivery timing, and final-total review. |
| 4 | Thu Dec 31 | Madison Square Garden seating and event-layout refresh | Sourced refresh proposal | Madison Square Garden seating guide 2027 | `web/src/data/venues` proposal only; `/venues/msg` | Saved-event activity repeatedly includes MSG. Refresh named sections, capacity, access, and the fact that concert maps differ from sports layouts. |
| 5 | Fri Jan 1 | Super Bowl LXI at SoFi: event and venue planning guide | Sourced event/venue refresh proposal | Super Bowl LXI SoFi Stadium guide; SoFi Stadium seating | `/venues/sofi-stadium`; NFL event guide | The NFL confirms Super Bowl LXI at SoFi Stadium on Feb. 14, 2027. Use official dates and venue facts; do not promise inventory or availability. |
| 6 | Sat Jan 2 | NBA All-Star 2027 Phoenix: what fans need to know | Event explainer + social carousel | NBA All-Star 2027 tickets; Phoenix All-Star Weekend | Phoenix city/category pages; new blog explainer | Official NBA materials confirm the Feb. 19–21 weekend and multiple fan events, creating several distinct search intents. |
| 7 | Sun Jan 3 | Retire stale World Cup “upcoming” language | Editorial cleanup | World Cup 2026 stadium guide; World Cup 2026 results | `/world-cup-2026/*` and related blog copy | The tournament ended July 19, 2026. Keep useful venue facts as archive/reference content and remove future-tense or unsupported current-market wording. |

## Page refresh queue

1. `/venues/msg` — update event layout guidance, access notes, and schedule freshness.
2. `/venues/sofi-stadium` — add the official Super Bowl LXI date as a sourced upcoming event fact, if the live feed returns it.
3. Phoenix city/category pages — add NBA All-Star Weekend context only where the event feed contains current entries.
4. `/world-cup-2026/*` — convert “upcoming” framing to completed-event reference pages.
5. Blog posts with platform-price, price-history, or alert language — rewrite around fees, delivery, section verification, and official event sources before any refresh or promotion.

## Competitor gap to exploit

SeatGeek and StubHub both explain the broad buying process. TicketScan can be more useful by combining the event page with a venue-specific checklist: exact local time, event-specific seating map, backup sections, delivery deadline, ticket type, and final checkout review. That is a defensible editorial edge because the site already owns venue, city, team, and event-discovery data.

## Distribution notes

- Lead magnet CTA: “Download the final-checkout checklist.”
- Product CTA: “Find the event and review its onsale details.”
- Venue CTA: “Check the venue guide before choosing a section.”
- Do not promote the old `content-calendar-2weeks.json` copy until its stale claims are removed.
- No page should be edited live by this agent; venue changes belong in a sourced proposal under `output/content/refresh-proposals/`.

## Sources used

- [NFL: Super Bowl LXI event information](https://www.nfl.com/super-bowl/event-info/)
- [NBA: 2027 All-Star FAQ](https://www.nba.com/news/nba-all-star-faq-2027)
- [FIFA: 2026 World Cup final recap](https://www.fifa.com/en/articles/final-live-watch-teams-tickets)
