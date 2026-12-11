# Post-Signup Activation Sequence — 2026-12-11

Status: proposed copy and logic; no automation implemented.

## Trigger and suppression

- Trigger: registered user has no `watchlist` row 24 hours after signup.
- Audience: users with explicit marketing consent; do not enroll newsletter-only subscribers automatically.
- Suppress when: the user adds a watchlist item, unsubscribes, hard-bounces, complains, or receives a support/legal suppression.
- Stop the sequence when the user adds a watchlist item.

## Email 1 — Day 1

**Subject:** Start with one event you actually want to attend

**Preview:** Search by city, artist, team, venue, or category and save the details in one place.

Hi {{first_name}},

The easiest way to get started with TicketScan is to search for one real event: a concert, game, show, or tournament match you may attend.

Search by city, artist, team, venue, or category. When you find a useful listing, review the date, venue, onsale details, seating guidance, and links to places selling tickets.

Save the event to your watchlist so it is easy to revisit while you make plans.

**CTA:** Search events  
**URL:** https://www.ticketscan.io/dashboard

## Email 2 — Day 3

**Subject:** The five details to check before you buy a ticket

**Preview:** A quick checklist for dates, seats, fees, delivery, and buyer protection.

Hi {{first_name}},

Before you click buy, take one minute to check:

1. Is the date and venue correct?
2. Is the seat or admission type clearly identified?
3. What is the final total after fees and delivery?
4. When and how will the ticket be delivered?
5. What happens if the ticket is invalid, delayed, or the event changes?

TicketScan helps you find event details and the places selling tickets. Use the checklist above on the seller’s checkout page before paying.

**CTA:** Browse upcoming events  
**URL:** https://www.ticketscan.io/dashboard

## Email 3 — Day 7

**Subject:** Save the events you may want to revisit

**Preview:** Keep dates, venues, onsale information, and buying links handy.

Hi {{first_name}},

Still deciding what to see? Add an event to your TicketScan watchlist. It gives you one place to revisit the event date, venue, seating guidance, onsale information, and buying links.

That is useful when a tour has multiple dates, a game moves venues, or you are comparing plans across cities.

**CTA:** Open TicketScan  
**URL:** https://www.ticketscan.io/dashboard

## Success metrics

- Primary: first watchlist add within 7 days of enrollment.
- Secondary: search click, event-detail view, outbound seller click, unsubscribe, and hard bounce.
- Measurement: 7 days after each message; add a holdout once at least 50 eligible users exist.
- Required fields: campaign ID, consent timestamp, send/delivery status, open, click, watchlist add, outbound click, unsubscribe, bounce, and complaint.

## Implementation note

The current backend has signup and watchlist tables but no lifecycle queue, marketing-consent field, engagement events, or campaign-send log. Add those controls before enabling automation.
