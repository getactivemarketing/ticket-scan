# Paid Ads → CRO Handoff — 2026-12-26

Paid activation remains blocked by measurement and destination QA, not by a
lack of draft creative.

## Required before launch

1. Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from landing through signup and outbound seller click.
2. Validate `search_submit`, `signup_complete`, `newsletter_success`, and `outbound_ticket_click` in GTM Preview / GA4 DebugView.
3. Test anonymous mobile traffic from an ad into `/dashboard`; verify search, event details, and Ticketmaster/TicketNetwork links.
4. Recheck `/onsales` freshness and seller links before using onsale creative.
5. Keep `/compare` out of the first paid test until its current behavior and measurement are revalidated.

## Recommended first test

After instrumentation passes, run a small Google Search event-discovery test
to `/dashboard`. Test venue-guide traffic separately because it is
research-oriented. Do not mix their conversion readouts.

## Measurement caution

The current analytics dashboard has no paid traffic, pageview, UTM, or
conversion attribution. No page-level winner or loser, CPA, ROAS, CTR, or
budget reallocation can be named from the available evidence.
