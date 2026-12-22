# CRO Handoff — Paid Ads — 2026-12-22

Paid traffic remains on hold because no platform reporting or verified
conversion events are available.

## Landing-Page Findings

- Homepage, `/dashboard`, `/compare`, `/onsales`, and `/world-cup-2026/` returned
  HTTP 200 in a read-only production check.
- `/dashboard` is the cleanest candidate for an event-discovery test.
- `/onsales` is now reachable, but confirm current onsale/presale content and
  seller links before using it in an ad.
- Keep `/compare` out of the first paid test while price comparison is down.

## Highest-Priority Checks

- Add and verify `search_submit`, `signup_complete`, `newsletter_success`, and
  `outbound_ticket_click` events after successful actions.
- Persist first-touch and latest-touch `utm_source`, `utm_medium`,
  `utm_campaign`, and `utm_content` without sending sensitive user data.
- Keep event date, venue, onsale/presale timing, and seller links visible near
  the top of each matching destination.
- Validate mobile load speed and CTA visibility before spending.

## Proposed First Test

Use one factual event-discovery angle on `/dashboard`, capped at $10/day on
Google Search, only after measurement passes. Change one variable at a time;
do not scale from CTR alone.

