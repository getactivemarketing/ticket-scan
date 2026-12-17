# CRO Handoff — Activation Gap — 2026-12-17

## Snapshot

- Total users: **282**
- Users with at least one saved event: **159 (56.4%)**
- Users with no saved events: **123 (43.6%)**
- New users in the API’s last-seven-day window: **0**
- New-user activation gap today: **0**

The broad opportunity is still meaningful, but the current API cannot distinguish “never found a relevant event” from “did not understand the next step” or “bounced.”

## Recommended experiment

Make the empty watchlist state a single-step invitation:

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, and buying links handy.

CTA: **Find an event**

After the first save, show the named event and a reversible reassurance:

> Saved to your watchlist. You can remove it anytime.

## Instrumentation request

Track `onboarding_view`, `event_search`, `event_detail_view`, `watchlist_add`, `watchlist_view`, and `outbound_ticket_click`, keyed to an anonymous/session identifier and user id only after consent/authentication. Report signup → first search, search → event detail, event detail → save, and save → outbound click.

Do not frame this as free price tracking or an alert setup flow while those product features are unavailable.
