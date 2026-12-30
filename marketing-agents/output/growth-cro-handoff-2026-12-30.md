# Growth → CRO Handoff — 2026-12-30

## Finding

There were **0 signups in the last 7 days**, so no new activation cohort can be evaluated today. Across the lifetime user base, **161 of 284 users (56.7%)** have saved at least one event; **123 users (43.3%)** have none.

## Recommendation

Test a clearer ownership-framed empty state and first-save confirmation:

- Empty state: “**Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.”
- First save: “**Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.”

This uses the endowment effect and commitment/consistency without implying price tracking or alerts.

## Measurement

Instrument `watchlist_empty_view`, `watchlist_added`, and `watchlist_second_add`, with signup and source context. Primary metric: saved-event rate among new signups. Secondary metric: second-save rate within 14 days. Do not claim uplift until a measurable cohort exists.
