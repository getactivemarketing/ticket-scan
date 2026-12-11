# Onboarding Improvement Specification — 2026-12-11

## Evidence

The current seven-day signup cohort has 3 users and 1 saved event (33.3%). Two users have no saved event. The sample is too small for a reliable benchmark, but it supports an activation test.

## Proposed flow

1. Signup success screen: “Find one event to save.”
2. Offer city, team/artist, and venue shortcuts plus the main search field.
3. Keep the user in the search context after signup where possible.
4. After save, show: “Saved. Next: check the date, venue, and where to buy.”
5. Link to saved events and the relevant venue guide.

## Copy constraints

Use “save,” “onsale,” “presale,” “venue guide,” and “where to buy.” Do not mention price tracking, price history, alerts, predictions, savings statistics, or buy/wait calls.

## Measurement

Fire events only after confirmed API success: `signup_complete`, `search_submitted`, `event_viewed`, `watchlist_add`, `saved_event_viewed`, `onsale_cta_click`, and `outbound_seller_click`. Include event ID, category, venue, city, page path, logged-in state, and UTM fields; never send email addresses, JWTs, target prices, or raw API responses.

## Test

Control: current post-signup destination. Variant: guided first-save flow. Primary metric: first-save conversion within 24 hours. Secondary metrics: time-to-save, saved-event revisit within 14 days, seller click, and signup error rate.

