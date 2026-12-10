# Paid Ads → CRO Handoff — 2026-12-10

## Measurement constraint

There is no authenticated paid-media report, so paid conversion rates, bounce
rates, CPC, CPA, ROAS, and landing-page winner/loser decisions are unavailable.
Do not infer them from admin totals or organic/direct activity.

## Landing-page checks before launch

- `/dashboard`: verify anonymous event search and outbound seller-link flows on mobile.
- `/onsales`: verify the onsale/presale feed is populated and dates render correctly.
- `/venues`: verify venue facts, sections, capacity, and event links are current.
- `/compare`: keep out of primary paid rotation until behavior and measurement are revalidated.
- `/world-cup-2026/`: do not use as a primary destination without confirming its post-tournament framing.

## Measurement work required

1. Preserve `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` through the landing and signup flow.
2. Validate `search_initiated`, `signup_completed`, `newsletter_subscribe`, and `outbound_ticket_click` in GTM Preview/GA4 DebugView.
3. Add a seven-day export path for campaign, ad set, landing page, and conversion reporting.
4. Report mobile load time and conversion by landing page once paid data is available.

## Recommendation

Start with the event-finder and onsale-calendar variants after QA. Test venue-guide
traffic separately because it is more research-oriented. Hold all budget
reallocation until seven days of attributable data and an approved target CPA
are available.
