# Paid Creative Refresh — 2026-12-19

**Status:** Drafts only. Nothing uploaded. Copy follows the current product
status: event discovery, onsale/presale timing, venue guidance, and links out
to sellers. It does not mention price tracking, price history, alerts, savings,
buy timing, or TicketScan price data.

## Variation 1 — Event discovery

### Google Search

- H1: `Find Events Near You` (20/30)
- H2: `Concerts, Sports, Shows` (23/30)
- H3: `Start Your Ticket Search` (25/30)
- D1: `Find concerts, sports, and shows by city, date, and event type.` (64/90)
- D2: `Check the event details, then follow the seller link that fits.` (63/90)
- Destination: `/dashboard`
- UTM content: `search-event-discovery-v2`

### Meta

- Primary text: `Looking for a game, concert, or show? Find the event, check the details, and see where to continue your ticket search.`
- Headline: `Find Events Faster`
- Description: `Search by city and type`
- Destination: `/dashboard`
- UTM content: `meta-event-discovery-v2`

## Variation 2 — Onsale planning

### Google Search

- H1: `Know When Tickets Go Live` (25/30)
- H2: `Find Presale Dates Fast` (23/30)
- H3: `Plan Your Ticket Search` (24/30)
- D1: `Check an event's onsale or presale timing before the window opens.` (67/90)
- D2: `Confirm the date, venue, and seller path before making your plan.` (65/90)
- Destination: `/onsale` only after production QA; otherwise a verified event page
- UTM content: `search-onsale-planning-v2`

### Meta

- Primary text: `Presales move fast. Check the event details and onsale timing before the window opens.`
- Headline: `Plan Around The Onsale`
- Description: `Dates and seller links`
- Destination: `/onsale` only after production QA; otherwise a verified event page
- UTM content: `meta-onsale-planning-v2`

## Variation 3 — Venue research

### Google Search

- H1: `Know The Venue Before You Go` (28/30)
- H2: `Sections, Capacity, Tips` (24/30)
- H3: `Explore Venue Guides` (21/30)
- D1: `Review seating sections, capacity, and practical venue tips before you go.` (73/90)
- D2: `Do the venue homework, then follow the event's seller link.` (60/90)
- Destination: matching verified `/venues/[slug]` page
- UTM content: `search-venue-research-v2`

### Meta

- Primary text: `The ticket is only part of the plan. Check sections, capacity, and venue tips before you choose an event.`
- Headline: `Know The Venue First`
- Description: `Sections, capacity, tips`
- Destination: matching verified venue guide
- UTM content: `meta-venue-research-v2`

## Testing notes

- Test one angle at a time; do not call a winner from CTR alone.
- Require a verified downstream event before judging performance.
- Hold each variant for at least three days or 100 clicks only after
  attribution is working.
- Do not upload until destination content, mobile layout, policy review, and
  UTM/event QA pass.
