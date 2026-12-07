# Signup Flow Optimization Spec — 2026-12-07

## Recommendation

Keep email + password registration for now. Do not split email and password into separate visits, and do not add social login before the first-party flow is instrumented. The immediate problem is not field count; it is that a successful signup sends the user to a blank dashboard without carrying forward the intent that caused signup.

## Proposed flow

```text
1. User selects “Save this event” while anonymous.
2. Registration opens with a small context line:
   “Create a free account to save [event name] and revisit its date, venue, and seller links.”
3. User enters email, password, and confirmation.
4. Success returns to the event or search context.
5. User saves the event, sees a confirmation, and can continue browsing.
6. Optional preferences ask for city/category only after the first save.
```

For a navbar-originated signup, use the same form but replace event context with: “Save events and keep your ticket search organized.”

## Wireframe description

Desktop and mobile share one narrow card:

```text
[TicketScan logo]
Create your free account
Save events and revisit dates, venues, and seller links.

Email address        [                         ]
Password             [                         ]
Confirm password     [                         ]

[ Create account ]

Already have an account? Sign in
```

When an event context exists, add a compact event summary above the form: event name, date, and venue. Do not show any price or alert promise.

## Friction decisions

- Social login: backlog until email registration has a baseline and error breakdown. It adds provider setup, privacy, account-linking, and support complexity.
- Email-only first step: reject for now. It creates a second conversion step before the account has a useful saved-event state and does not remove the need for password creation.
- Preferences during signup: defer. Ask for one city/category after the first saved event so the account has immediate value first.
- Progress indicator: use only in onboarding after signup, not on the one-screen account form. “Step 1 of 2” is useful when a second step is guaranteed; it is distracting on a single registration page.

## Error and accessibility requirements

- Keep password length validation before the request and return a clear server error for duplicate email.
- Preserve entered email after an error; never echo a password.
- Use a live region for success/error feedback.
- Return focus to the first invalid field.
- Preserve only allow-listed internal return paths; never accept an arbitrary redirect URL.

## Success criteria

- Registration completion event fires once after JWT storage succeeds.
- At least one saved-event action is measurable within 10 minutes.
- A user who signs up from an EventCard can return to that event without repeating the search.
- No public copy promises price monitoring, price history, price-drop alerts, or purchase timing calls.
