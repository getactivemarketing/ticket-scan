# CRO Handoff — 2026-12-29

## Activation gap

- New users in the last 7 days: **0**
- New users in that cohort with no saved event: **0**
- Lifetime users with ≥1 saved event: **161 / 284 (56.7%)**
- Lifetime users with no saved event: **123 / 284 (43.3%)**

The zero-sized recent cohort does not establish that onboarding is healthy. Search starts, onboarding steps, bounce, and first-value events are not instrumented.

## Recommended instrumentation

Capture privacy-safe events for `signup`, `first_search`, `watchlist_empty_view`, `watchlist_added`, `watchlist_second_add`, and `venue_guide_opened`. Add `last_seen_at` or an equivalent activity event so retention cohorts can be measured without treating signup age as engagement.

## Copy recommendation

Empty watchlist:

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

After first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

This uses ownership and commitment without promising disabled product functionality.
