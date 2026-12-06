# CRO Handoff — Activation Gap — 2026-12-06

## Observed signal

- 279 registered users.
- 1 signup in the rolling seven-day cohort.
- That user has 0 saved events, so the activation gap is 1 of 1 (100%).
- Overall, 158 users have at least one saved event and 121 have none.

## What is not known

The admin API does not expose search starts, result views, empty-result states, onboarding completion, CTA clicks, bounce, or session recency. Do not infer why the new user did not save an event.

## Recommendation

Make the first-save action explicit immediately after a successful search:

> Save this event so it’s ready when you are. We’ll keep the date, venue, onsale details, venue guidance, and official ticket links together in your saved events.

Use **Save this event** as the primary CTA. In the empty saved-events state, use:

> Your first saved event is one search away — try a team, artist, venue, or city.

## Measurement request

Instrument `search_started`, `search_result_viewed`, `save_event_clicked`, `save_event_succeeded`, and `saved_events_opened`, with signup cohort and event source. Then compare signup-to-first-save conversion by onboarding variant. No uplift estimate is justified from today’s sample.
