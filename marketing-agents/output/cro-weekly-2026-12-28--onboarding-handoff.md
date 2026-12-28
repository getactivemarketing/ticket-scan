# Growth Handoff — Onboarding Improvements — 2026-12-28

## Build request

Implement a two-screen post-signup onboarding path:

1. Preserve originating event/query context through registration.
2. Show an account-ready screen with one primary `Save event` or `Search
   events` action.
3. After the first save, show a confirmation with `Open watchlist` and a venue
   guide link when available.
4. Route direct signups to a focused dashboard search state.
5. Keep skip available and safe.

## Acceptance metrics

Instrument and report:

- registration success by source path;
- onboarding shown and completed;
- first save within 60 seconds;
- first save within 24 hours;
- watchlist view within 24 hours;
- venue guide open and seller outbound click from the saved event;
- 7-day return visit.

## Product guardrail

This handoff must not add a price-alert setup step or promise notification when
prices change. The current supported loop is saved event → onsale/presale and
venue information → seller link.
