# CRO Handoff — Growth Snapshot 2026-12-27

## Observed activation data

- Total users: **284**
- New users in the last 7 days: **0**
- New users with zero saved events: **0**
- Users with at least one saved event: **161 (56.7%)**
- Users with no saved events: **123 (43.3%)**

There is no current activation cohort to optimize against today. The 56.7% figure is a lifetime baseline, not a conversion rate for a recent cohort.

## Recommendation

Ship a low-risk ownership cue in the empty watchlist state:

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

After the first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

Instrument these events before claiming an uplift:

1. `watchlist_empty_view`
2. `watchlist_added`
3. `watchlist_second_add`
4. `watchlist_return_visit`

Use “saved an event” as the activation milestone. Do not use “set a price alert” while price tracking is down.

## Engineering prerequisite

Add a privacy-safe `last_seen_at` or activity-event model. Without it, the growth agent cannot calculate active, at-risk, or churned users from actual visits.
