# CRO Handoff — 2026-12-04

The live admin API shows 1 signup in the last 7 days and 0 saved events for that cohort. The current activation gap is therefore 1 of 1 (100%). The API does not expose search, bounce, onboarding, or return-visit events, so the cause is unknown.

## Recommendation

After a successful search, make the first save action explicit:

> Save this event so it’s ready when you are. We’ll keep the date, venue, onsale details, venue guidance, and official ticket links together in your saved events.

Primary button: **Save this event**

Empty saved-events state: **Your first saved event is one search away — try a team, artist, venue, or city.**

## Instrumentation requested

- `signup_completed`
- `search_submitted`
- `event_save_clicked`
- `event_saved`
- `official_ticket_link_clicked`
- `saved_events_returned`

Measure signup-to-first-save conversion, first-session save rate, and seven-day return rate before assigning an uplift estimate.
