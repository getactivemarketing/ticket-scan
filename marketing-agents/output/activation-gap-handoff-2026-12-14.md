# Activation Gap Handoff — 2026-12-14

The production API reports **2** users in the rolling 7-day signup cohort;
**1** has a saved event and **1** has not, for a **50.0%** cohort activation
rate.

## Recommended CRO test

On the post-signup empty state, test this progress cue:

`1. Find an event → 2. Save it → 3. Check the date and onsale details`

Primary CTA: **Find an event**. Measure first saved event within 24 hours;
secondary metrics are return within 7 days and outbound seller-link clicks.

## Instrumentation gap

The admin API exposes signups and saved-event rows, but not search events,
onboarding completion, page visits, or outbound clicks. Add privacy-safe event
telemetry before diagnosing why the one user did not activate.

## Guardrail

Do not describe a saved event as price tracking, and do not promise alerts or
price movement notifications while the product-status restriction is active.
