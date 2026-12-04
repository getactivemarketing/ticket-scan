# Onboarding Improvement Spec — 2026-12-04

## Target

Newly registered users with zero saved events. The live snapshot shows 279 users and 261 saved-event rows, but the current API does not expose the user-level zero-save cohort as a count.

## Flow

1. After signup, show one sentence: “Find one event you may want to attend.”
2. Offer search by artist/team, city, venue, and date.
3. On event detail, explain what saving preserves: event date, venue, onsale details, and ticket links.
4. Confirm the save with a compact success state and link to the saved-event view.
5. Let the user skip without blocking account use.

## Copy constraints

Do not mention price tracking, price history, price drops, alerts, predictions, or buy/wait recommendations. Use concrete event-planning value only.

## Measurement

Events: `signup_complete`, `search_submitted`, `event_viewed`, `watchlist_add`, `saved_event_viewed`, `onsale_cta_click`, `outbound_seller_click`, and `onboarding_skipped`. Include cohort assignment and UTM source; exclude email addresses and JWTs.

## Handoff

Run a 25% rollout, compare signup-to-first-save and saved-event revisit, and keep the control group until the 30-day retention read is complete.
