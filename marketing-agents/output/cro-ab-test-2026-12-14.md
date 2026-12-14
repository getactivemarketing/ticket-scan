# A/B Test Specification — Pending Save Recovery

## A/B Test: Recover the event that caused signup

**Page:** Anonymous EventCard save flow → `/register` → post-registration first-run state

**Hypothesis:** If TicketScan preserves the event ID and return path when an
anonymous visitor clicks save, then the percentage of signup starters who save
that event within the same session will increase by 20% relative to the current
flow, because the user will not need to repeat the search or remember the event.

**Control:** Anonymous save opens the existing overlay. `Sign Up Free` links to
`/register` without event context. Successful registration redirects to the
generic `/dashboard`.

**Variant:** The overlay links to `/register?returnTo=/dashboard&eventId=…`.
After registration, the app restores the pending event, saves it once, and shows
a confirmation card with event name, date, venue, and links to the watchlist and
event/seller details. If restoration fails, show a recoverable message and a
search link.

**Primary metric:** `pending_save_completed / signup_start` for users who entered
registration from an anonymous save attempt.

**Secondary metrics:**

- `signup_complete / signup_start`;
- `watchlist_add / signup_complete`;
- time from signup completion to first saved event;
- `event_detail_view` after signup;
- `outbound_seller_click` within seven days;
- registration error rate and duplicate-save error rate;
- seven-day return session rate.

**Guardrails:**

- no increase in registration failures or API errors;
- no duplicate watchlist rows for the pending event;
- no increase in immediate logout or bounce after registration;
- no price-alert, trend, or price-history copy in either arm.

**Sample size needed:** Baseline is currently unavailable. Run an instrumentation
validation period first. After baseline, size the test for a 20% relative lift
with 80% power and 95% confidence using the observed control completion rate.
If traffic is too low for a powered split test, use a sequential rollout with a
pre-registered minimum of 100 eligible signup starters per arm and label the
result directional, not conclusive.

**Duration:** Minimum 14 days after instrumentation validation and until the
pre-registered sample is reached. Include at least one weekend because event
search intent is likely seasonal.

**Implementation:**

1. Add a signed/validated pending-event payload or server-side short-lived
   pending-save record. Do not put arbitrary raw API payloads in the URL.
2. Preserve `eventId`, return path, event name, date, venue, and city only after
   validating the event against the current search result or API response.
3. Add `signup_start`, `signup_complete`, `pending_save_started`,
   `pending_save_completed`, and `watchlist_add` events.
4. Make the save operation idempotent.
5. Reconcile client events with the watchlist row for a controlled test cohort.
6. Add a feature flag so the variant can be disabled without a deploy.

**Decision rule:** Ship the variant if it improves the primary metric without
violating guardrails and the result is statistically credible. If the sample is
underpowered, keep or iterate the variant based on qualitative errors and report
the result as directional.
