# TicketScan Content Calendar — Week of December 7, 2026

## Editorial call

This week is built around verified December demand and event-discovery utility. The 2026 men's World Cup is over; it is not a current campaign. The timely soccer opportunity is the FIFA Women's World Cup Brazil 2027: FIFA's first ticket sales phase runs December 1–8, before the final draw on December 11. Other priorities are holiday events, NBA/NHL holiday schedules, college bowl travel, and Super Bowl LXI planning.

Public copy must not claim live price tracking, price history, price-drop alerts, buy/wait recommendations, or TicketScan-derived price statistics. TicketScan's role in these pieces is event discovery, onsale/presale information, venue guidance, and outbound links; seller checkout and terms remain the source of truth.

## Priority plan

| Priority | Assigned day | Topic | Format | Primary keyword | Target page or section | CTA / handoff |
|---|---|---|---|---|---|---|
| P0 | Mon Dec 7 | FIFA Women's World Cup Brazil 2027 first sales phase: what fans can buy before the draw | Blog/update | `Women's World Cup 2027 tickets` | New blog post; link from soccer category and homepage editorial slot | Newsletter signup for sales-phase updates; SEO Agent to validate FIFA dates and terms |
| P0 | Tue Dec 8 | Holiday ticket checkout checklist: compare the exact event, seat, fees, delivery, and protection | Blog refresh + social | `holiday concert tickets` / `compare ticket fees` | Refresh `how-to-compare-ticket-prices-after-fees`; add lead-magnet CTA | Lead magnet download; Social Agent gets five snippets |
| P1 | Wed Dec 9 | NBA Christmas and holiday hoops: schedule, onsale details, and arena-planning links | Service guide | `NBA Christmas tickets 2026` | NBA category page plus city/category pages with qualifying events | Search events; save a specific event to the watchlist |
| P1 | Thu Dec 10 | College bowl ticket buyer's guide: verify matchup, venue, delivery, and travel before paying | Blog post | `college bowl game tickets` | College-football category; link Camp Randall/college venue guides where relevant | Venue-guide clicks; SEO Agent receives bowl and travel keywords |
| P1 | Fri Dec 11 | Brazil 2027 Women's World Cup draw-day explainer: what changes after the draw | Blog update | `Women's World Cup 2027 schedule` | Update the Dec 7 post; add official FIFA source links | Newsletter signup; no unsupported match-specific inventory claims |
| P2 | Sat Dec 12 | New Year's Eve events: a five-minute venue and seller check | Social carousel + short guide | `New Year's Eve concert tickets` | City pages with verified events; social link to event search | Event discovery; use only confirmed event/onsale facts |
| P2 | Sun Dec 13 | January 2027 event-planning roundup: concerts, theater, NBA, NHL, and family shows | Newsletter + social | `January 2027 events` | Newsletter; category and city hubs | Newsletter signup and dashboard search |

## Refresh queue

1. `web/src/data/blog.ts` — refresh `world-cup-2026-ticket-guide` only to add a clear post-tournament note and point readers toward Brazil 2027; do not present 2026 as upcoming.
2. `web/src/data/blog.ts` — refresh `best-time-to-buy-concert-tickets` to remove any price-history or timing claims and make it a general decision checklist.
3. `/venues/barclays-center` — use the sourced proposal from `output/content/refresh-proposals/2026-12-04-barclays-center.md`.
4. `/venues/camp-randall-stadium` — use the sourced proposal from `output/content/refresh-proposals/2026-12-05-camp-randall-stadium.md`.
5. `how-to-compare-ticket-prices-after-fees` — the Dec 7 draft is usable; add an above-the-fold email CTA and verify every seller-policy link before publishing.

## Competitor gap assessment

- SeatGeek is talking about conversational discovery and predictive intelligence; TicketScan should own a plain-language “what is this ticket product?” checklist that explains event identity, seat identity, final total, delivery, and protection.
- StubHub's consumer utility is strongest at marketplace checkout. TicketScan can differentiate before checkout with venue-specific arrival, seating, and bag-policy guidance tied to the event search.
- Both competitor spaces leave room for a source-linked sales-calendar format: official onsale/presale time, what is known, what is not known, and the exact page to verify it.
- Do not imitate competitor price or savings claims while TicketScan price data is unavailable.

## Mix and measurement

- 3 evergreen/service articles or updates
- 2 timely event explainers
- 1 newsletter asset
- 1 social-led utility guide

Measure search impressions/clicks, newsletter signups, event-search starts, watchlist adds, and outbound seller clicks only after analytics instrumentation is repaired. This calendar is a production plan, not a claim that any item has already won traffic.

## Sources checked

- [FIFA: tickets go on sale](https://www.fifa.com/en/tournaments/womens/womensworldcup/brazil-2027/articles/tickets-to-go-on-sale-tomorrow)
- [FIFA: sales phases](https://www.fifa.com/en/tournaments/womens/womensworldcup/brazil-2027/articles/womens-world-cup-2027-sales-phases)
- [NBA: 2026–27 schedule](https://www.nba.com/news/2026-27-nba-regular-season-schedule)
- [TFL Q4 2026 ticket market report](https://tflgroup.com/q4-2026-ticket-market-report-tfl/)
- [TicketScan competitor notes, Dec. 4](./analytics/competitor-notes-2026-12-04.md)
