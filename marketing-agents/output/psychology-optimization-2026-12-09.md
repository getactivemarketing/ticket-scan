# Psychology Optimization — 2026-12-09

The requested `marketing-psychology` skill is unavailable, so this is a
manual recommendation.

## Principle: commitment and consistency

**Where:** Post-signup dashboard and the first saved-event state.

**Exact copy/UX change:** Replace a generic account-success message with:

> You’re 1 step from a useful shortlist: search for an event, then save it to
> keep the date, venue, onsale timing, and ticket links handy.

Add a compact two-step indicator: **1. Find an event → 2. Save it**. Preserve
the originating search or event context after registration so the next action
is concrete rather than a blank dashboard.

**Expected impact:** Reduce post-signup ambiguity and increase first saved-event
completion. This is a hypothesis, not a measured lift; instrument
`signup_complete`, `results_rendered`, `watchlist_add`, and `saved_event_view`
before evaluating it.

**Guardrail:** Do not add urgency, social-proof counts, scarcity claims, or
price/alert language unless each claim is backed by a live, verified source.
