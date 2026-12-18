# Paid Ads Handoff to CRO — 2026-12-18

Paid activation remains blocked by measurement and destination QA, not by a
lack of draft creative.

## Priority checks

1. Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from
   landing through signup and outbound seller click.
2. Validate `search_submit`, `signup_complete`, `newsletter_success`, and
   `outbound_ticket_click` in GTM Preview / GA4 DebugView.
3. Test anonymous mobile traffic from an ad into `/dashboard`; verify search,
   event details, and Ticketmaster/TicketNetwork links.
4. Restore and QA `/onsales` before using onsale creative, or keep that ad
   group paused.
5. Keep `/compare` out of the first paid test until behavior and measurement
   are revalidated.

## Recommended first test

After instrumentation passes, run a small event-discovery Search test to
`/dashboard`. Test venue-guide traffic separately because it is
research-oriented. Do not mix their conversion readouts.

No page-level winner or loser can be named from the current evidence.

