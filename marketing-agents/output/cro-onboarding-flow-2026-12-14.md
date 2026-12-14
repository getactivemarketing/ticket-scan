# Lightweight Onboarding Flow — 2026-12-14

## Goal

Move a new account from registration to one useful saved event in under 60
seconds, while keeping the flow skippable and honest about current capabilities.
The first-run job is organizing event research, not setting a price alert.

## Recommended three-step flow

### Step 1 — Confirm the user's intent

If signup began from an anonymous save, automatically restore that event and show:

```text
Saved to your watchlist
[Event name]
[Date] · [Venue]
```

Actions: `View event`, `Open watchlist`, and a quiet `Search another event` link.

If signup was generic, show `Find your first event` with a `Start searching`
button and a `Skip for now` link.

### Step 2 — Optional preference nudge

After the first save, offer one compact preference step:

```text
What should we help you find?
[Sports] [Concerts] [Theater] [World Cup 2026]
Where do you usually go?
[Choose a city]
[Continue] [Skip]
```

Store only the selected category/city if the backend supports it. Do not make
this step a prerequisite for using search or the watchlist.

### Step 3 — Explain the repeat-use job

```text
You’re set
Your saved event keeps its date, venue, and seller links together.
Check back when you’re ready to review the event or buy from the seller.
[Open watchlist]
```

Include onsale/presale timing when the event has verified data. Do not imply
automatic price monitoring or price-change notifications.

## Mobile-first behavior

- one task per screen;
- sticky primary action at the bottom, with safe-area padding;
- 44px minimum tap targets;
- progress label only if there are multiple required steps;
- preserve the pending event through refresh and back navigation;
- make `Skip` visible but secondary, never hidden in a menu.

## Empty-watchlist completion card

When a user opens an empty watchlist outside onboarding, show:

```text
Your watchlist is empty
Save an event so its date, venue, and seller links are easy to revisit.
[Search Events]
[Browse Onsales]
```

If a recent search exists in local/session state, add `Resume your last search`.
Do not show an empty price chart, target-price field, or alert setup prompt.

## Events to measure

`onboarding_started`, `onboarding_step_viewed`, `onboarding_step_completed`,
`onboarding_skipped`, `pending_save_completed`, `watchlist_view`, and
`saved_event_open`.

Primary success: first saved event within the first session. Secondary success:
watchlist revisit or event/seller detail click within seven days.
