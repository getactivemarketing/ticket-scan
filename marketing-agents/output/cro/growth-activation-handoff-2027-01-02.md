## CRO Handoff — Activation Gap — 2027-01-02

### Finding

- 285 registered users total.
- 161 users have at least one saved-event row: 56.5% lifetime activation by this definition.
- 1 user registered in the last 7 days; that user has 0 saved-event rows.
- The current API does not expose first search, event detail, empty-watchlist view, or visit events, so the reason for non-activation is unknown.

### Recommended test

On the first authenticated empty-watchlist view, use:

> Your watchlist is your ticket shortlist. Save an event now so it’s one click away when you’re ready to check dates, venues, and where to buy.

Primary CTA: **Find an event to save**

Secondary links: **Browse venue guides** · **See upcoming onsales**

Track: `empty_watchlist_view`, `event_search_started`, `event_detail_viewed`, `watchlist_added`, `watchlist_second_add`, and `activation_24h`.

### Guardrails

Do not use “set a price alert,” “we’ll tell you when it drops,” price-history claims, or buy/wait recommendations. Price tracking is currently down.

### Success metric

Primary: percentage of new signups with a first `watchlist_added` within 24 hours. Secondary: event-detail → saved-event conversion. The current seven-day cohort is n=1, so treat this as instrumentation and experiment setup, not a statistically meaningful baseline.
