# Psychology-Driven Optimization — 2026-12-25

## Principle

Reciprocity, paired with the endowment effect.

## Touchpoint

The first-save confirmation and empty watchlist state.

## Exact copy/UX change

Empty state:

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, venue guide, and official buying links handy.

Primary CTA: **Find an event**

After save:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Your event page keeps the details, venue guide, onsale timing, and official places to buy together. You can remove it anytime.

## Expected impact

Test for higher signup-to-first-save completion and more watchlist revisits.
The mechanism is immediate utility plus a clear sense of ownership and
reversibility. This is a hypothesis; no lift is claimed without
instrumentation.

## Measurement

Track `signup_completed`, `watchlist_added`, and `watchlist_revisited`, with
variant and source context. Read out first-save completion and seven-day
revisit rate.
