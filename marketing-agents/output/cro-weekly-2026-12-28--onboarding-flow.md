# Lightweight Onboarding Flow — 2026-12-28

## Goal

Get a new account from signup to one useful saved event in under 60 seconds,
without requiring a preference questionnaire. The current durable value is an
organized event shelf with date, venue, onsale/presale details where available,
venue guidance, and seller links.

## Flow

### Step 1 — Account ready

Shown immediately after registration. If signup began from a card, display the
original event. If not, show a focused search form.

Copy: **Your account is ready.**

Supporting line: “Save an event to keep its date, venue, onsale details, and
seller links easy to revisit.”

Primary: `Save this event` or `Search events`

Secondary: `Skip for now`

### Step 2 — Search or confirm

For contextual signup, one click saves the originating event. For direct
signup, present city and event/artist/team fields with the city prefilled only
when it came from a trusted referral. Keep date filters optional.

Show visible progress: `Step 1 of 2` for account, `Step 2 of 2` for saved event.

### Step 3 — Saved confirmation

Copy: **Saved — {{event_name}} is on your watchlist.**

Next actions: `Open watchlist` (primary) and `Browse {{venue_name}} guide`
(secondary when a guide exists). A small `Add another event` link can support
power users without competing with the primary action.

## Mobile wireframe

```text
┌─────────────────────────┐
│ 2 of 2 · Save an event  │
│                         │
│ Your account is ready   │
│ Keep this event handy   │
│                         │
│ [ Event name           ] │
│ Date · Venue · Onsale  │
│                         │
│ [ Save event           ] │
│       Skip for now      │
└─────────────────────────┘
```

## Principles

- Maximum two required screens after registration.
- Every step changes the user’s state or makes the next action obvious.
- Skip is available, but the recommended action remains visible.
- No social login, favorites questionnaire, or notification permission request
  in the first version.
- No price alerts, target prices, trend signals, or “when it drops” copy.

## Success metrics

`register_success → first_save_after_signup` within 60 seconds; completion of
contextual onboarding; watchlist view within 24 hours; seller outbound click
from a saved event; 7-day return visit. Measure time-to-first-save rather than
assuming signup itself is activation.
