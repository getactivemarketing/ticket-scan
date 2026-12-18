# Onboarding Improvement Specification — 2026-12-18

## Evidence

The 2026-12-18 dashboard shows one signup and one saved-event addition in the rolling 24-hour window. Volume is too low for a benchmark, and the admin API does not expose the full funnel.

## Proposed flow

1. Signup success: “Find one event to save.”
2. Offer city, team/artist, and venue shortcuts plus the main search field.
3. Preserve search context after signup where possible.
4. After confirmed save: “Saved. Next: check the date, venue, and where to buy.”
5. Link to saved events and the relevant venue guide.

## Measurement

Fire events only after confirmed API success: `signup_complete`, `search_submitted`, `event_viewed`, `watchlist_add`, `saved_event_viewed`, `onsale_cta_click`, and `outbound_seller_click`.

Include event ID, category, venue, city, page path, logged-in state, and UTM fields. Never send email addresses, JWTs, target prices, or raw API responses.

## Test

Control: current post-signup destination. Variant: guided first-save flow. Primary metric: first save within 24 hours. Secondary metrics: time-to-save, saved-event revisit within 14 days, seller click, and signup error rate.
