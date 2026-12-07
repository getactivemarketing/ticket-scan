# Campaign Proposal — Event Discovery: Onsale & Venue Intent

**Status:** Ready for account-owner review; not launched. No Google Ads or Meta
write connection is available.

## Hypothesis

People searching for a specific event, onsale/presale timing, venue details, or
where to buy will click a factual TicketScan result that helps them identify the
event and seller path.

## Audience

- US searchers using event, artist, team, venue, onsale, presale, or “where to
  buy” language.
- Start with high-intent phrase and exact match terms after a real search-terms
  export is available.
- Exclude support, jobs, ticket templates, resale-policy research, and free/
  streaming intent only after query evidence confirms they are irrelevant.
- Do not activate Meta retargeting until consent and audience population are
  verified.

## Structure

1. `Event discovery` — broad event/category searches → `/dashboard`.
2. `Onsale and presale` — timing searches → `/onsales`.
3. `Venue research` — sections/capacity searches → matching venue guide.

Keep each ad group tightly matched to its destination. Do not mix venue and
onsale claims in one test.

## Budget and duration

- Google Search: $10/day, 7 days, hard cap $70.
- Meta: $0 initially. A $5/day retargeting test may be added only after a
  verified consent-compliant audience exists.
- No budget increase until 100 clicks or 3 days of measurable data, whichever
  is later.

## Landing pages

- `/onsales` for sale-window intent.
- Relevant event page when the event-specific URL is known.
- `/dashboard` for broad event discovery.
- Venue guide only for seating, capacity, and venue-tip queries.

Every destination must show the promised event or guide content on mobile, with
one clear CTA and a buyer note to confirm fees, delivery method, section,
availability, and final total on the seller site.

## Success criteria

Required before evaluating performance:

- Valid `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` values.
- Verified `search_submit`, `signup_complete`, and `outbound_ticket_click`
  events.
- Campaign, ad group, and keyword IDs reconciled to the analytics export.
- No destination 404s, empty event feeds, or ad disapprovals.

After the baseline exists, define a target CPA with the account owner. Do not
invent a CPA or ROAS target from missing data.

## Stop conditions

Pause before spending further if attribution is missing, the destination is
not message-matched, an ad is disapproved, or spend accumulates without a
verified conversion event.

## Launch checklist

- [ ] Connect read-only reporting, then write access only after approval.
- [ ] Record campaign/ad-group IDs and approved daily caps.
- [ ] Upload one RSA per ad group using the approved creative batch.
- [ ] Apply only query-confirmed negatives.
- [ ] QA mobile landing pages and seller-link clicks.
- [ ] Run one clean reporting day before changing bids or budgets.
