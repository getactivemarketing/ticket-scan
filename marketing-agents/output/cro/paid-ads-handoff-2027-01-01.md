# Paid Ads → CRO Handoff — 2027-01-01

Paid activation remains blocked by measurement validation, not by a lack of
creative.

## Live destination check

The latest spot-check found HTTP 200 responses for `/`, `/dashboard`,
`/onsales`, `/compare`, and `/world-cup-2026/`. This confirms reachability
only; it does not prove that feeds, seller links, or conversion events work.

## Required before launch

1. Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from
   landing through signup and outbound seller click.
2. Validate `search_submit`, `signup_complete`, `newsletter_success`, and
   `outbound_ticket_click` in GTM Preview/GA4 DebugView.
3. Test anonymous mobile traffic from an ad into `/dashboard`; verify search,
   event details, and Ticketmaster/TicketNetwork outbound links.
4. Recheck `/onsales` freshness and seller links before using onsale creative.
5. Keep `/compare` out of the first paid test until its behavior and
   measurement are revalidated.

## Recommended first test

After instrumentation passes, run a small event-discovery Search test to
`/dashboard`. Test venue-guide traffic separately because it is research
intent. Do not mix the conversion readouts.

## Creative handoff

Three compliant concepts are in `../ads/ad-creatives-2027-01-01.md`:
event discovery, onsale/presale timing, and venue context. Price and alert
concepts were intentionally excluded because those product claims are
currently unsupported.

## Measurement caution

No page-level winner or loser, CPA, ROAS, CTR, or budget reallocation can be
named from the available evidence. Connect platform exports and first-party
events before spending against these drafts.
