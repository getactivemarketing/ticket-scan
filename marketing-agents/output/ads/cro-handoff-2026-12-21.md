# CRO Handoff — Paid Ads — 2026-12-21

Paid traffic remains on hold because no platform reporting or verified
conversion events are available.

## Highest-priority checks

- Verify `/dashboard` supports anonymous event search and reaches a useful
  event detail page.
- Verify `/onsales` returns HTTP 200 with current onsale/presale content before
  using it in ads.
- Keep event date, venue, onsale/presale timing, and seller links visible near
  the top of matching destinations.
- Keep `/compare` out of the first paid test until its current behavior is
  revalidated.
- Add and verify `search_submit`, `signup_complete`, `newsletter_success`, and
  `outbound_ticket_click` events after successful actions.
- Persist first-touch and latest-touch UTM parameters without sending
  sensitive user data.

## Proposed first test

Use one factual event-discovery or onsale angle, one destination, and a capped
$10/day Google Search test only after measurement passes. Change one variable
at a time and do not scale from CTR alone.
