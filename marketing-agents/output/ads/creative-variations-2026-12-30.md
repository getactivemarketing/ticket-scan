# Paid Ad Creative Variations — 2026-12-30

**Status:** Drafts for review only. No ad-platform write connection is
available, so nothing was uploaded.

Copy uses only supported claims: event discovery, onsale/presale timing,
venue guidance, and links out to sellers. It does not claim price tracking,
price history, alerts, savings, buy timing, or TicketScan price data.

## Variation 1 — Event discovery

### Google Search

- Headline 1: `Find Events Near You`
- Headline 2: `See Where To Buy`
- Headline 3: `Search TicketScan`
- Description 1: `Find concerts, sports, and shows, then check the date and venue.`
- Description 2: `Open event details and follow an available seller link. Fewer tabs.`
- Destination: `/dashboard`
- UTM content: `search-event-discovery-v7`

### Meta

- Primary text: `Looking for a game, concert, or show? Find the event, check the details, and see where to continue.`
- Headline: `Find Events Faster`
- Description: `Search by city and type`
- Destination: `/dashboard`
- UTM content: `meta-event-discovery-v7`

## Variation 2 — Onsale and presale planning

### Google Search

- Headline 1: `Know When Tickets Go Live`
- Headline 2: `Check Presale Dates`
- Headline 3: `Plan Your Ticket Search`
- Description 1: `Find onsale and presale timing before the ticket window opens.`
- Description 2: `Check the event details, then follow the seller link when ready.`
- Destination: `/onsales` only after freshness and link QA
- UTM content: `search-onsale-planning-v7`

### Meta

- Primary text: `Presale coming up? Check the event details and onsale timing before the queue opens.`
- Headline: `Plan Around The Onsale`
- Description: `Dates first. Guesswork later.`
- Destination: `/onsales` only after freshness and link QA
- UTM content: `meta-onsale-planning-v7`

## Variation 3 — Venue homework

### Google Search

- Headline 1: `Know The Venue Before You Go`
- Headline 2: `Sections, Capacity And Tips`
- Headline 3: `Explore Venue Guides`
- Description 1: `Review sections, capacity, and practical venue tips before checkout.`
- Description 2: `Do the seat homework first, then find events at the building.`
- Destination: matching verified `/venues/[slug]` page
- UTM content: `search-venue-homework-v7`

### Meta

- Primary text: `Before you choose a seat, know the building. Check sections, capacity, and practical venue tips.`
- Headline: `Know The Venue First`
- Description: `Venue facts. Fewer surprises.`
- Destination: matching verified venue guide
- UTM content: `meta-venue-homework-v7`

## Launch checks

1. Confirm message match between each ad and its destination.
2. Validate destination content and seller links on mobile and desktop.
3. Confirm UTM persistence and conversion events before spending.
4. Keep `/compare` out of paid copy until its live feature set is revalidated.
5. Do not call a winner from CTR alone; require verified downstream events.
