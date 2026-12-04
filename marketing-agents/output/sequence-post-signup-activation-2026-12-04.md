# Post-Signup Activation Sequence — 2026-12-04

**Status:** Proposed copy and logic; no automation implemented.

## Trigger and suppression

- Trigger: a registered user has no watchlist row 24 hours after signup.
- Suppress when: the user adds a watchlist row, unsubscribes, hard-bounces, or receives a support/legal suppression.
- Audience: registered users who gave marketing consent. Do not use newsletter-only addresses unless they separately satisfy the consent rule.

## Email 1 — Day 1

**Subject:** Start with one event you actually want to attend

**Preview:** Search by city, artist, team, or venue and save the details in one place.

Hi there,

The easiest way to get started with TicketScan is to search for one real event: a concert, game, show, or tournament match you may attend.

Search by city, artist, team, venue, or category. When you find a useful listing, you can review the date, venue, onsale details, seating guidance, and links to the places selling tickets.

Save the event to your watchlist so it is easy to revisit while you make plans.

**CTA:** Search events  
**URL:** https://www.ticketscan.io/dashboard

## Email 2 — Day 3

**Subject:** The five details to check before you buy a ticket

**Preview:** A quick checkout checklist for dates, seats, fees, delivery, and buyer protection.

Hi there,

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

**Preview:** Keep dates, venues, and buying links handy while you make your plans.

Hi there,

Still deciding what to see? Add a few events to your TicketScan watchlist. It gives you one place to revisit the event date, venue, seating guidance, onsale information, and buying links.

That is especially useful when a tour has multiple dates, a game moves venues, or you are comparing plans across cities.

**CTA:** Open TicketScan  
**URL:** https://www.ticketscan.io/dashboard

## Success metrics

- Primary: first watchlist add within 7 days of signup.
- Secondary: event-search click, event-detail view, outbound seller click, and unsubscribe rate.
- Instrumentation required: recipient-level campaign IDs and events for delivered, opened, clicked, watchlist-added, event-viewed, outbound-clicked, unsubscribed, bounced, and complained.
- Initial measurement window: 7 days after each message; compare against a holdout once at least 50 eligible users exist.

## Implementation notes

The current backend has signup and watchlist tables but no lifecycle queue, consent field, engagement events, or campaign-send log. Add those controls before enabling automated sends. Do not adapt the legacy activation emails without removing unsupported price-feature language.
