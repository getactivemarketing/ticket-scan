## Paid creative variations — 2026-12-13

Drafts for account-owner review only. No ad account write connection is
available, so nothing was uploaded. Copy uses only currently supported
TicketScan surfaces: event discovery, onsale/presale timing when the
destination is restored, venue guidance, and seller links.

### Variation 1 — The event-search shortcut

**Google Search**

- Headline 1: Find Your Next Event (22/30)
- Headline 2: Search Concerts & Sports (24/30)
- Headline 3: See Where To Buy (17/30)
- Description 1: Search concerts, sports, and shows, then check details and seller links.
- Description 2: Fewer tabs, clearer event details, and a simpler way to start.

**Meta**

- Primary text: Looking for a game, concert, or show? Find the event, check the details, and see where to continue.
- Headline: Find Events. Buy Informed.
- Description: Event search made easier

- Destination: `/dashboard`
- UTM content: `event-search-shortcut-v1`

### Variation 2 — The venue homework angle

**Google Search**

- Headline 1: Know The Venue Before You Go (29/30)
- Headline 2: Seating Sections And Tips (26/30)
- Headline 3: Explore Venue Guides (21/30)
- Description 1: Check sections, capacity, access tips, and events before choosing your seat.
- Description 2: A little venue homework beats discovering the obstructed view after checkout.

**Meta**

- Primary text: The ticket is only half the plan. Check sections, capacity, access tips, and events for your venue.
- Headline: Check Your Venue First
- Description: Sections, capacity, and tips

- Destination: matching `/venues/[slug]` page
- UTM content: `venue-homework-v1`

### Variation 3 — The presale reminder

**Google Search**

- Headline 1: Find Presale Dates Fast (23/30)
- Headline 2: Know When Tickets Go Live (27/30)
- Headline 3: Start Your Ticket Search (24/30)
- Description 1: Check event details and onsale timing before you plan your ticket search.
- Description 2: Fewer missed windows. Clearer dates. Less ticket-tab detective work.

**Meta**

- Primary text: Presales move fast. Check the event details and onsale timing before the window opens.
- Headline: Know When Tickets Go Live
- Description: Timing, without the guesswork

- Destination: **hold until `/onsales` returns HTTP 200**; otherwise use a
  matching event page only after QA
- UTM content: `presale-reminder-v1`

### QA notes

- Do not upload until each destination returns the promised content on mobile
  and desktop.
- Do not use the `/onsales` destination while the deployed route is 404.
- Add and verify UTMs before launch; currently no UTM persistence is confirmed.
- Do not add price-tracking, price-alert, savings-statistic, comparison,
  trend, or buy-timing language until Product Status is cleared.
- Test one message angle at a time and do not name a winner without verified
  downstream conversion events.

