# Paid Creative Variations — 2026-12-24

**Status:** Drafts for review only. No ad account write connection is
available, so nothing was uploaded.

Copy uses only supported product claims: event discovery, onsale/presale
timing, venue guidance, and links out to sellers. It does not claim price
tracking, price history, alerts, savings, buy timing, or TicketScan price data.

## Google Search variations

### 1. Christmas-week event finder

- H1 (24/30): `Find Holiday Events`
- H2 (25/30): `Concerts Sports And Shows`
- H3 (22/30): `See Where To Buy`
- D1 (79/90): `Search holiday concerts, sports, and shows by city, then review the event details.`
- D2 (82/90): `Check the date, venue, and seller path before checkout. Fewer tabs, less ticket chaos.`
- Destination: `/dashboard`
- UTM content: `search-holiday-event-v1`

### 2. Onsale timing

- H1 (24/30): `Find Presale Dates Fast`
- H2 (26/30): `Know When Tickets Go Live`
- H3 (25/30): `Plan Your Ticket Search`
- D1 (82/90): `Find an event, check its onsale or presale time, then follow the seller link.`
- D2 (83/90): `Keep the important details together before the queue opens. Your tabs can rest.`
- Destination: `/onsales` only after current production content is verified
- UTM content: `search-onsale-timing-v2`

### 3. Venue homework

- H1 (29/30): `Know The Venue Before You Go`
- H2 (27/30): `Sections Capacity And Tips`
- H3 (24/30): `Explore Venue Guides`
- D1 (83/90): `Review seating sections, capacity, and practical venue tips before choosing an event.`
- D2 (86/90): `Do the seat homework first, then check event details and continue to the seller.`
- Destination: matching verified venue guide
- UTM content: `search-venue-homework-v2`

## Meta variation

### 4. The tab avalanche

- Primary text (119/125 visible): `Your ticket search has enough tabs already. Find the event, check the date and venue, then see where to continue.`
- Headline (23/40): `Simplify Your Ticket Search`
- Description (27/30): `Events, dates, seller links`
- Destination: `/dashboard`
- UTM content: `meta-tab-avalanche-v2`

## Testing rules

- Change one variable at a time: angle, headline, primary text, or image.
- Hold each variant for at least three clean attributed days or 100 clicks,
  subject to the approved cap.
- Do not call a winner from CTR alone; require a verified downstream event.
- Do not upload until destination content, mobile layout, UTM persistence, and
  conversion-event QA pass.
