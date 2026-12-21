# Content briefs for Agent 1 — 2026-12-21

These briefs are constrained by `marketing-agents/PRODUCT-STATUS.md`. They must not claim TicketScan price tracking, price history, price-drop alerts, target-price alerts, buy/wait/hold calls, or TicketScan-derived price statistics.

## Brief 1 — “How to read a concert onsale and presale schedule”

- Intent: informational; fans who see multiple sale windows and do not know what each means.
- Target: `/blog/how-to-read-concert-onsale-presale-schedule`.
- Primary answer: an onsale is the public sales window; a presale is an earlier, eligibility-controlled window; dates/times are event-specific and should be checked with the seller.
- Required sections: onsale vs presale, timezone checks, presale-code/eligibility rules, queues and inventory, fees and final checkout, what to do when a date changes.
- Internal links: `/onsales`, one city page, one venue guide, `/faq`.
- Evidence: only TicketScan’s displayed event and onsale fields plus general ticket-buying guidance. No price claims.

## Brief 2 — “How to use a stadium seating guide”

- Intent: practical venue research.
- Target: evergreen guide linked from venue pages.
- Primary answer: use the section map to compare sightlines, access, entrances and distance from the field/court; confirm the exact section/row on the seller listing.
- Required sections: section names, sightline tradeoffs, entry/exit, accessibility, weather/roof where verified, capacity/source note.
- Internal links: three verified stadium guides, `/venues`, `/faq`.
- Evidence: official venue data already present in `web/src/data/stadiums/` and `team-venues/`.

## Brief 3 — “Ticket checkout checklist: compare the all-in total”

- Intent: transactional support without promising TicketScan prices.
- Target: refresh or replace the outdated ticket-buying mistakes article.
- Primary answer: before paying, compare the same event/date/section, delivery method, fees, seller guarantee, refund terms and final checkout total.
- Required sections: exact event identity, speculative listings, fees, delivery, seller domain, screenshots/receipts, what TicketScan does and does not do.
- Internal links: `/faq`, `/how-it-works`, `/tickets`, `/venues`.
- Prohibited: “TicketScan found the cheapest price,” platform-wide fee statistics presented as current facts, price drops, price history and alerts.

## Brief 4 — Blog cleanup proposals

Review these existing topics before publishing new posts:

- `ticketmaster-vs-seatgeek-comparison`
- World Cup price/platform comparison posts
- “best time to buy” posts that cite TicketScan data
- sports posts claiming percentage price drops

For each, either rewrite around general buyer process and seller verification, or mark it for retirement. Do not leave a stale title/excerpt even if the body is edited.
