# CRO handoff — 2026-12-11

## Activation gap

Production shows **3 signups** in the last seven days and **2 users with zero saved events**. Cohort activation is **33.3%**. The API does not expose search history, onboarding completion, or bounce behavior, so the reason for the gap is unknown.

## Recommended test

Instrument the path from signup to first saved event, then test a post-save progress cue:

> **1 step done:** Event saved. Next: check the date, venue, and where to buy.

Keep the call to action grounded in available functionality: saved events, onsale/presale timing, venue guidance, and outbound purchase links. Do not add copy about price tracking, price history, alerts, or buy/wait signals.

## Measurement

Add privacy-conscious events for `signup_completed`, `search_submitted`, `event_viewed`, `event_saved`, `saved_events_viewed`, and outbound ticket-link clicks. Compare signup-to-first-save conversion and time-to-save against a control. Store a daily cohort snapshot so tomorrow’s “vs Yesterday” is not reconstructed from a prose report.
