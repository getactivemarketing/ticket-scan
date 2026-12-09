# CRO Handoff — Activation Gap — 2026-12-09

**Audience:** CRO Agent (Agent 6)

- Rolling seven-day signups: **3**
- Activated with at least one saved event: **0 (0.0%)**
- Activation gap: **3 (100.0%)**
- Platform total: **281 users**, **158 users with a saved event**

The API does not expose search, onboarding, session, or funnel events, so the
cause is not proven. Test a post-signup state that preserves the user’s search
context and gives one obvious next action:

> Search events without an account. Create one when you want to save an event.

Recommended first experiment: after registration, return the user to the
event/search context they came from and show **Save this event** plus links to
verified venue and onsale information. Measure `signup_complete`,
`watchlist_add`, and first saved-event view before judging lift.
