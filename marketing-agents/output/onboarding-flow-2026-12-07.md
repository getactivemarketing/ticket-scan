# First-Run Onboarding Design — 2026-12-07

## Goal

Move a new account from “created” to “one useful saved event” in under 60 seconds. The onboarding should make TicketScan’s current value obvious: event discovery, onsale/presale timing, venue context, and a personal list of events to revisit.

## Recommended three-step flow

### Step 1 — Choose an interest (optional)

Prompt: “What are you looking for?”

Choices: Sports, Concerts, Theater, World Cup 2026, or Skip.

Use the choice to set a suggested category/search, not to block progress. Store only the preference needed for personalization.

### Step 2 — Choose a city (optional)

Prompt: “Where should we start?”

Show a searchable city field with a small set of popular suggestions and “Use another city.” Use the city as the initial dashboard value.

### Step 3 — Save your first event

Prompt: “Find an event to save”

Open the dashboard search with the selected city/category prefilled. Each result should offer “Save event.” After success, show the saved event name, date, venue, and a link to details/seller information.

If the user arrived from an EventCard, skip Steps 1–2 and restore that event directly. The fastest route should be one click after signup.

## Screen sketch

```text
[Step 2 of 3]  Where should we start?

[ Orlando                         v ]

Popular nearby: Miami · Tampa · Atlanta

[Continue]                         Skip
```

Final state:

```text
Saved to your watchlist
Chiefs vs Bills
Sun, Jan 11 · MetLife Stadium

[View saved event]  [Find another event]
```

## Product behavior

- Add “Skip for now” on preference steps, but make the first saved event the success milestone.
- Persist progress so refresh/back navigation does not restart the flow.
- If the API returns no results, offer a different city/category and a link to venue guides or onsale pages.
- If the user closes onboarding, return them to the dashboard with a compact “Finish setting up” card rather than a blocking modal.
- Avoid every price, price-history, trend, target, alert, and buy/wait reference.

## Growth handoff

Growth should own the onboarding content, completion nudges, and 7-day return message. The return message should say “Pick up where you left off: revisit your saved events and upcoming onsale dates,” not imply price movement or price monitoring.

## Measurement

Required events: `onboarding_started`, `onboarding_interest_selected`, `onboarding_city_selected`, `onboarding_skipped`, `search_submit`, `watchlist_add`, `onboarding_completed`, and `onboarding_abandoned`.

Primary success metric: first saved event within 10 minutes of signup. Secondary metrics: onboarding completion, 7-day return, event-detail view, and outbound seller click.
