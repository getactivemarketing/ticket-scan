# Paid Ads Handoff to CRO — 2026-12-16

Paid activation remains blocked by measurement and destination QA.

## Priority fixes

1. Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from landing through signup and outbound seller click.
2. Validate these events in GTM Preview and GA4 DebugView: `search_submit`, `signup_complete`, `newsletter_success`, and `outbound_ticket_click`.
3. Test anonymous mobile traffic from an ad directly into `/dashboard`; confirm search, event detail, and seller-link flow.
4. Restore `/onsales` before using onsale creative, or keep that campaign paused.
5. Keep `/compare` out of the first paid test until its current behavior is revalidated.

## Recommended first test

After instrumentation is verified, run a small Google Search test for event discovery to `/dashboard`. Keep venue-guide traffic in a separate campaign so research intent is not mixed with event-search intent.

## Measurement caution

The 2026-12-16 analytics report exposes no paid traffic, pageview, attribution, or comparison aggregates. Do not calculate CPA, ROAS, CTR winners, or losers from the current admin data.
