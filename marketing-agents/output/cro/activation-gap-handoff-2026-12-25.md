# CRO Handoff — Activation Gap — 2026-12-25

## Finding

The live admin API reports **284** users and **161** users with at least one
saved event. The last-seven-day signup cohort contains **2** users, and both
have saved events: cohort activation is **100%** today. The larger opportunity
is the **123 users (43.3%)** with no saved event overall.

## Recommended onboarding test

Test the first-save flow with a concrete ownership/value message:

> Save an event to keep the date, venue, onsale timing, venue guide, and official buying links handy.

After saving:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. You can remove it anytime.

Primary CTA: **Find an event**.

## Instrumentation needed

Track `search_started`, `event_viewed`, `signup_completed`,
`watchlist_added`, and `watchlist_revisited` with page/source context. Compare
signup-to-first-save completion and seven-day revisit rate; do not infer
activation from signup age alone.

## Caveat

The API does not expose search history, onboarding completion, page visits, or
bounce data, so the reason behind non-activation is not determinable from this
snapshot.
