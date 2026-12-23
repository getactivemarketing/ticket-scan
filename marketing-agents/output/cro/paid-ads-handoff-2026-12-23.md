# Paid Ads Handoff to CRO — 2026-12-23

Paid activation remains blocked by measurement and destination QA, not by a
lack of draft creative.

## Priority Checks

1. Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from
   landing through signup and outbound seller click.
2. Validate `search_submit`, `signup_complete`, `newsletter_success`, and
   `outbound_ticket_click` in analytics debug mode.
3. Test anonymous mobile traffic from an ad into `/dashboard`; verify search,
   event details, and Ticketmaster/TicketNetwork links.
4. Recheck `/onsales` freshness and seller links before activating onsale
   creative.
5. Keep `/compare` out of the first paid test until behavior and measurement
   are revalidated.

## Route Check

- `/` — HTTP 200
- `/dashboard` — HTTP 200
- `/onsales` — HTTP 200
- `/compare` — HTTP 200, but not an approved paid destination yet
- `/world-cup-2026/` — HTTP 308 canonical redirect to `/world-cup-2026`

## Recommended First Test

After instrumentation passes, run a small event-discovery Search test to
`/dashboard`. Test venue-guide traffic separately because it is
research-oriented. Do not mix their conversion readouts.

No page-level winner or loser can be named from the current evidence.
