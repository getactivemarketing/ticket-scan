# CRO Handoff — 2026-12-12

## Finding

The production API reports **3** users registered in the last 7 days. **1** has
saved an event and **2** have not, for a **33.3%** cohort activation rate.

## Recommended test

On the post-signup empty state, test a three-step progress cue:

`1. Find an event → 2. Save it → 3. Check the date and onsale details`

Primary CTA: **Find an event**. Measure first saved event within 24 hours;
secondary metrics are return within 7 days and outbound seller-link clicks.

## Instrumentation gap

The admin API exposes signups and saved-event rows, but not search events,
onboarding completion, page visits, or outbound clicks. Add privacy-safe event
telemetry before diagnosing why the two users did not activate.

## Guardrail

Do not describe a saved event as price tracking, and do not promise alerts or
price movement notifications while the product-status restriction is active.
