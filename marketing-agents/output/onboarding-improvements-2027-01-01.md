# Onboarding Improvement Specification — 2027-01-01

## Evidence

The live API reports 285 users and 265 saved-event rows, but no complete cohort funnel. The latest complete snapshot had 123 users with no saved item. GTM is present, but signup, saved-event, onsale, and seller-click success events are unverified.

## Proposed flow

1. Signup success: “Find one event to save.”
2. Offer city, team/artist, and venue shortcuts plus search.
3. Preserve the user's search context after registration.
4. After confirmed save: “Saved. Next: check the date, venue, and where to buy.”
5. Link to saved events and the relevant venue guide.
6. After the saved-event view, offer “Find another event.”

## Measurement

Fire only after confirmed API success: `signup_completed`, `search_started`, `event_viewed`, `watchlist_added`, `saved_event_viewed`, `onsale_opened`, and `outbound_seller_click`.

Include event ID, category, venue, city, page path, logged-in state, and UTM fields. Never send email addresses, JWTs, target prices, raw API responses, or price-related fields to GTM.

## Test

Control: current post-signup destination. Variant: guided first-save flow. Primary metric: first save within 24 hours. Secondary metrics: time-to-save, saved-event revisit within 14 days, seller click, and signup error rate.
