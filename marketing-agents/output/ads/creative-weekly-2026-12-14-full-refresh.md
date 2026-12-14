# Paid Creative Refresh — 2026-12-14

**Status:** Drafts only. Nothing uploaded. Copy follows the current product
status: event discovery, onsale/presale timing, venue guidance, and links out
to sellers. It does not mention price tracking, price history, alerts, savings,
buy timing, or TicketScan price data.

## Google Search — five variations

### 1. Event discovery

- H1: `Find Events Near You`
- H2: `Concerts, Sports, And Shows`
- H3: `See Where To Buy`
- D1: `Search concerts, sports, and shows, then check the event details.`
- D2: `Find the date, venue, and seller path before you continue to checkout.`
- Destination: `/dashboard`
- UTM content: `search-event-discovery-v1`

### 2. Specific-event lookup

- H1: `Looking For That Event?`
- H2: `Find The Date And Venue`
- H3: `Start Your Ticket Search`
- D1: `Look up a game, concert, or show and see where tickets are available.`
- D2: `Review the event details first, then follow the seller link that fits.`
- Destination: `/dashboard`
- UTM content: `search-specific-event-v1`

### 3. Fewer tabs

- H1: `Simplify Your Ticket Search`
- H2: `Find Events In One Place`
- H3: `Check Where To Buy`
- D1: `Keep the event date, venue, and seller links together while you search.`
- D2: `Start with the show you want, then confirm details before checkout.`
- Destination: `/dashboard`
- UTM content: `search-fewer-tabs-v1`

### 4. Venue homework

- H1: `Know The Venue Before You Go`
- H2: `Sections, Capacity, And Tips`
- H3: `Explore Venue Guides`
- D1: `Check seating sections, capacity, and practical venue tips before buying.`
- D2: `Review the building context, then follow the event’s seller link.`
- Destination: matching verified `/venues/[slug]` page
- UTM content: `search-venue-homework-v1`

### 5. Onsale timing

- H1: `Find Presale Dates Fast`
- H2: `Know When Tickets Go Live`
- H3: `Plan Your Ticket Search`
- D1: `Check an event’s onsale or presale timing before the window opens.`
- D2: `Confirm the date, venue, and seller path before you make a plan.`
- Destination: `/onsale` only after it returns HTTP 200; otherwise hold
- UTM content: `search-onsale-timing-v1`

## Meta — three primary-text / headline combinations

### 6. Event-finder shortcut

- Primary text: `Looking for a game, concert, or show? Find the event, check the details, and see where to continue your ticket search.`
- Headline: `Find Events Faster`
- Description: `Search by city and event type`
- Destination: `/dashboard`
- UTM content: `meta-event-finder-v1`

### 7. Venue context

- Primary text: `The ticket is only part of the plan. Check sections, capacity, and venue tips before you choose an event.`
- Headline: `Know The Venue First`
- Description: `Sections, capacity, and tips`
- Destination: matching verified venue guide
- UTM content: `meta-venue-guide-v1`

### 8. Presale planning

- Primary text: `Presales move fast. Check the event details and onsale timing before the window opens.`
- Headline: `Plan Around The Onsale`
- Description: `Dates and seller links`
- Destination: `/onsale` only after restoration; otherwise a verified event page
- UTM content: `meta-onsale-timing-v1`

## Display / social image concepts — two

### 9. The tab avalanche

- Visual direction: several messy event tabs resolve into one clean TicketScan
  event card showing date, venue, and seller-link path.
- Overlay: `Find the event. See where to buy.`
- Supporting copy: `Search concerts, sports, and shows by city. Check the details before you continue.`
- CTA: `Find events`
- Destination: `/dashboard`
- UTM content: `display-tab-avalanche-v1`

### 10. Know the building

- Visual direction: verified venue bowl diagram with labeled sections plus a
  small capacity-and-tips callout. Use only sourced venue data.
- Overlay: `Know the venue before you go.`
- Supporting copy: `Explore seating sections, capacity, and practical venue tips before choosing an event.`
- CTA: `Read the guide`
- Destination: matching venue guide
- UTM content: `display-venue-guide-v1`

## Testing rules

- Test one variable at a time: angle, headline, or image.
- Hold each variant for at least 3 days or 100 clicks before judging, only if
  attribution is valid.
- Do not call a winner from CTR alone; require a verified downstream event.
- Do not upload until destination content, mobile layout, policy review, and
  UTM/event QA pass.
