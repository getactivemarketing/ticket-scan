# Signup Flow Optimization — 2026-12-28

## Recommendation

Keep email + password + confirmation for the first iteration. Do not add a
large preference questionnaire or email-only account creation yet. The current
backend and JWT flow already support the form; the higher-confidence issue is
lost intent after registration, not the number of fields.

Social login is a later experiment. It requires provider setup, account
linking, recovery, privacy review, and measurement. It should follow the
search-first and intent-preservation fixes rather than precede them.

## Proposed flow

```text
Visitor searches
  → clicks Save event
  → contextual signup prompt
  → Create account (email, password, confirm password)
  → Account ready: [original event] + Save event
  → Saved confirmation
  → View watchlist | Browse venue guide
```

For direct `/register` visits:

```text
Create account
  → Account ready
  → Search for an event (focused city/keyword form)
  → Save event
```

## Form changes

- Add a short “Free account” line: “Save events, keep onsale details handy,
  and revisit seller links in one place.”
- Keep visible password requirements before submit.
- Preserve the existing confirm-password validation.
- Add `source_path` and optional event id to local state/return URL; validate
  the return path against same-origin routes.
- Keep all errors inline and specific; never erase entered email on a failed
  submit.
- Add a compact progress marker only to the contextual flow: `1 of 2 — Create
  account` then `2 of 2 — Save your event`.

## Post-signup screen

Headline: **Your account is ready**

Body: **Save this event so its date, venue, onsale details, and seller links are
easy to revisit.**

Primary: `Save event`

Secondary: `Skip for now`

After success: **Saved. Open your watchlist or browse the venue guide.**

Do not use “set a price alert,” “we’ll notify you when it drops,” price
history, trend, or buy/wait language.

## Acceptance criteria

- A save-originated signup returns to the originating event/result context.
- A direct signup returns to a focused first-search state.
- Registration success and first-save events are measurable.
- Refreshing or opening a second tab does not lose or misuse the return path.
- A user can skip the contextual save without being trapped.
