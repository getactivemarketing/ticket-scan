# Paid Ad Creative Variations — 2026-12-18

**Status:** Drafts for review only. No ad-platform write connection is
available, so these were not uploaded.

All copy uses supported claims: event discovery, onsale/presale timing, venue
guidance, and links to Ticketmaster or TicketNetwork where available. It does
not claim price tracking, price history, price alerts, savings, buy timing, or
TicketScan price data.

## Variation 1 — Event discovery

### Google Search

- Headline 1 (30): `Find Your Next Live Event`
- Headline 2 (30): `Search Concerts & Sports`
- Headline 3 (30): `See Where To Buy`
- Description 1 (90): `Find concerts, sports, and shows, then check details and where to buy.`
- Description 2 (90): `Fewer tabs, clearer event information, and a saner place to start.`

### Meta

- Primary text (125 visible): `Looking for a game, concert, or show? Find the event, check the details, and see where to buy.`
- Headline (40): `Find Events Near You`
- Description (30): `Search events by city`

- Destination: `/dashboard`
- UTM content: `event-discovery-v3`

## Variation 2 — Onsale planner

### Google Search

- Headline 1 (30): `Know When Tickets Go Live`
- Headline 2 (30): `Check Presale Details Fast`
- Headline 3 (30): `Plan Your Ticket Search`
- Description 1 (90): `Check event details and onsale timing before you plan your ticket search.`
- Description 2 (90): `Be ready before the queue opens. Ticket hunting is chaotic enough already.`

### Meta

- Primary text (125 visible): `Presale coming up? Check the event details and onsale timing before the window opens.`
- Headline (40): `Be Ready for Onsale`
- Description (30): `Plan before the queue`

- Destination: `/onsales` only after HTTP 200 and content QA
- UTM content: `onsale-planner-v3`

## Variation 3 — Venue homework

### Google Search

- Headline 1 (30): `Know The Venue Before You Go`
- Headline 2 (30): `Sections, Capacity And Tips`
- Headline 3 (30): `Explore Venue Guides`
- Description 1 (90): `Review sections, capacity, access tips, and events before choosing your seats.`
- Description 2 (90): `A little venue homework beats discovering the obstructed view after checkout.`

### Meta

- Primary text (125 visible): `The ticket is only half the plan. Check sections, capacity, access tips, and events first.`
- Headline (40): `Check Your Venue First`
- Description (30): `Sections, capacity, and tips`

- Destination: Matching `/venues/[slug]` page after mobile and desktop QA
- UTM content: `venue-homework-v3`

## Launch checks

1. Confirm message match between ad, destination, and current event/venue data.
2. Validate the destination and seller links on mobile and desktop.
3. Confirm UTM persistence and conversion events before spending.
4. Do not name a winner until attributable campaign data exists.

