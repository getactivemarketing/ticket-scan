# Paid Ads → CRO Handoff — 2026-12-06

## Current constraint

There is no authenticated paid-media report, so page-level paid conversion
rates, bounce rates, CPC, and landing-page winner/loser decisions are not
available. Do not infer them from organic or direct traffic.

## Landing-page recommendations

- Use `/onsales` for presale/onsale creative after checking that the current feed is populated.
- Use a verified venue page for venue-guide creative; confirm the venue facts and event links are current.
- Use `/dashboard` for event-discovery creative only after anonymous search and outbound seller-link flows are QA-verified.
- Do not use `/world-cup-2026/` as a primary paid destination without confirming it is framed for the post-tournament state.

## Measurement checks before launch

1. Preserve `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` through search and signup.
2. Validate `search_initiated`, `signup_completed`, `newsletter_subscribe`, and `outbound_ticket_click` events in the browser and analytics destination.
3. Confirm event deduplication and that outbound seller clicks are attributed to the original paid session.
4. Report mobile load time and conversion by landing page once a paid export is available.

## Proposed test sequence

Start with the presale-calendar and event-finder variants. Test venue-guide
traffic separately because its intent is research-oriented and should not be
judged against a direct event-search conversion target. Hold any budget
reallocation until seven days of attributable data and an approved target CPA
are available.
