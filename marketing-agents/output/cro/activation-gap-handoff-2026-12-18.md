## CRO handoff — 2026-12-18

Live admin snapshot: **283 users**, **263 saved-event rows**, **160 users with
at least one saved event**, and **123 users with none**. The rolling seven-day
signup cohort contains **1 user; 0 are in the activation gap**.

Interpretation: the newest cohort is fully activated, but the historical
empty-watchlist population remains the larger opportunity. The current API
does not expose search history, onboarding completion, or visit recency, so do
not infer why those 123 users did not save an event.

Recommended experiment: test the empty-state copy and single CTA in
`psychology-optimization-2026-12-18.md`. Instrument `onboarding_view`,
`event_search`, `watchlist_add`, and `outbound_ticket_click` before measuring
conversion.

Constraint: do not use price tracking, alert, price-history, or buy/wait claims
in the experiment copy.
