# Psychology Optimization — 2027-01-01

## Recommendation

**Principle:** Endowment effect, reinforced by commitment and consistency.

**Touchpoint:** Authenticated empty-watchlist state and the confirmation after a user saves their first event.

## Exact copy / UX change

Empty state:

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

Primary CTA: **Find an event to save**

After first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

Secondary links: **Browse venue guides** · **See upcoming onsales**

## Why this fits the current product

It gives ownership language a concrete benefit that is currently true: saved events collect onsale details, venue information, and links to buy. It avoids unavailable price tracking, alert, and recommendation claims.

## Measurement

Instrument `watchlist_empty_view`, `event_search_started`, `event_detail_viewed`, `watchlist_added`, `watchlist_second_add`, and `activation_24h`.

Primary metric: percentage of new signups with a first saved event within 24 hours. Secondary metric: event-detail → saved-event conversion. The current activation-gap cohort is n=1, so use this as an experiment setup, not a statistically meaningful lift estimate.
