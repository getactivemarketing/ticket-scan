# Signup Flow Optimization — 2026-12-14

## Recommendation

Keep email + password registration as the first implementation. Do not add
Google/Apple login before the event-context recovery path and analytics are in
place; social login can reduce typing but will not fix the current loss of intent.
Do not use an email-only account that asks for a password later: it creates an
unfinished-account state and adds a second interruption to a high-intent action.

Capture preferences after the first saved event, not before. Asking for favorite
teams, cities, or categories before the user has received value adds a survey to
the point of maximum intent.

## Proposed flow

### Entry A — generic signup

```text
/register
  ├─ Create your free account
  ├─ Email address
  ├─ Password (8+ characters)
  ├─ Confirm password
  └─ Create account
```

Copy:

> Find events, onsale dates, and venue details in one place. Save an event so
> its details and seller links are easy to revisit.

Keep the existing fields for now. Add password guidance before submission and
an inline error that identifies the field needing correction.

### Entry B — signup from an anonymous save

```text
/register?returnTo=…&pendingEvent=…
  ├─ Create your free account
  ├─ [Event summary: name, date, venue]
  ├─ Email address
  ├─ Password
  ├─ Confirm password
  └─ Create account and save event
```

The button should say `Create account and save event` only for this contextual
entry. The event summary reassures the user that their original action survived.

### Success state

After JWT creation, save the pending event idempotently and show:

```text
Saved to your watchlist
[Event name]
[Date] · [Venue]
[View event] [Open watchlist]
```

A secondary `Search another event` link is fine. Do not force a multi-field
preference form before showing this confirmation.

## Later enhancement: optional social login

Consider Google login only after baseline signup events exist and the current
flow has been tested. If added, keep email/password visible as the fallback and
ensure the same pending-event restoration runs for both paths. Apple login is a
separate product/security decision and should not be bundled into the first test.

## Wireframe notes

Desktop: a centered card with the form on the left and, only for contextual
signup, a compact event summary on the right. Keep the summary visually quiet;
the form remains the primary task.

Mobile: single-column card. Place the event summary above the email field, show a
small `Step 1 of 2` label only when the post-signup confirmation/onboarding step
is actually present, and keep the submit button above the fold.

## Acceptance criteria

- Registration from a save attempt retains a validated event context.
- Successful registration creates no duplicate watchlist rows on refresh/retry.
- Generic registration still redirects to a useful first-run state.
- Back navigation does not lose typed email or create a stale pending event.
- Errors are field-specific and accessible.
- No public copy promises price tracking, price history, trends, or alerts.
