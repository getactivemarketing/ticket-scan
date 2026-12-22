# CRO Handoff — Activation Gap — 2026-12-22

## Finding

The deployed admin API reports **2 signups in the last seven days**, and both have at least one saved event. Activation gap: **0 users (0.0%)** for the current seven-day cohort.

Across the full 284-user base, **123 users (43.3%)** have no saved event. This is an onboarding opportunity, not evidence of inactivity.

## Recommendation

Test a clearer empty-state CTA and post-save confirmation:

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, and official buying links handy.

After save, confirm the event name, venue, date, onsale timing, and official buying links. Do not mention price monitoring, alerts, or savings.

## Measurement needed

Instrument `signup_complete`, `event_search`, `watchlist_add`, `watchlist_view`, and `outbound_ticket_click`. Compare signup-to-first-save and first-save-to-watchlist-review rates.
