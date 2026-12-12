## Paid Ads → CRO Handoff — 2026-12-12

### Blocker

There is no authenticated paid-media report, and the live analytics check found no verified conversion events or UTM persistence. Paid landing-page winners, losers, CPA, ROAS, bounce rate, and conversion rate cannot be established.

### Recommended test order

1. `/onsales` for presale and onsale-date intent.
2. `/dashboard` for event-discovery intent after anonymous search and outbound seller-link QA.
3. `/venues` for venue-research intent, measured separately from event-search traffic.

Keep `/compare` out of the first paid test until the current comparison experience is verified. Do not use price-drop, price-history, or savings claims in landing-page or ad copy.

### Instrumentation acceptance criteria

- Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from landing through signup and outbound seller click.
- Verify `search_initiated`, `signup_completed`, `newsletter_subscribe`, `watchlist_add`, and `outbound_ticket_click` in the browser and analytics destination.
- Report mobile load time and conversion by landing page.
- Collect seven days of attributable data before any budget reallocation.
