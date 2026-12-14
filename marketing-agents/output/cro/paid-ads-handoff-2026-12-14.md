# Paid Ads Handoff to CRO — 2026-12-14

Paid activation is blocked by measurement and destination QA, not by a lack of
creative.

## Required before launch

- `/dashboard`: anonymous search, event detail, and seller-link flow on mobile.
- `/onsale`: restore the route and verify onsale/presale content, or keep it out
  of all ads.
- Venue pages: sections, capacity, tips, and event links visible before the
  seller CTA.
- `/compare`: exclude from the first paid test until behavior is revalidated.
- Add and verify UTM persistence: `utm_source`, `utm_medium`, `utm_campaign`,
  `utm_content`.

## Recommended test

Run the event-finder Search test to `/dashboard` first. Test venue-guide traffic
as a separate research-intent group. Do not mix their conversion readouts.

## Measurement request

Validate `search_submit`, `signup_complete`, `newsletter_success`, and
`outbound_ticket_click` in GTM Preview / GA4 DebugView. No page-level winner or
loser can be named from the current evidence.
