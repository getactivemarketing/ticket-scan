## Paid Ads → CRO Handoff — 2026-12-13

### Blockers

- No authenticated Google Ads or Meta report is available.
- Paid attribution and conversion events are not verified.
- UTM capture/persistence was not found.
- `/onsales` returned HTTP 404 in the live check.

### Recommended test order

1. `/dashboard` for event-discovery intent after anonymous search and seller-link QA.
2. Matching `/venues/[slug]` pages for venue-research intent.
3. `/onsales` only after the deployed route is restored and feed freshness is confirmed.

Keep venue and event-search traffic in separate ad groups. Keep `/compare` out
of the first paid test until the current comparison experience is verified.

### Acceptance criteria before spend changes

- Persist `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` from
  landing through signup and outbound seller click.
- Verify `search_initiated`, `signup_completed`, `newsletter_subscribe`,
  `watchlist_add`, and `outbound_ticket_click` in the browser and analytics
  destination.
- Restore `/onsales` or remove it from campaign links.
- Report mobile load time and conversion by landing page.
- Collect seven days of attributable data before pausing, boosting, or
  reallocating budget.

