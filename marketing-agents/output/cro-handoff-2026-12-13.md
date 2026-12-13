# CRO handoff — 2026-12-13

## Activation gap

The production admin API reports **3 new users in the last 7 days** and **2 with zero saved events**. Cohort activation is **33.3%**. The API cannot identify whether the gap comes from search failure, onboarding confusion, or an immediate bounce.

## Recommended experiment

After signup, keep the user on the event-discovery path and show a concrete next step:

> **Your account is ready. Find an event, then save it so it’s easy to revisit.**

After the first save, show:

> **1 step done:** Event saved. Next: check the date, venue, and where to buy.

Use “saved events” language. Do not frame the next step as setting a price alert or imply that TicketScan monitors prices.

## Instrumentation required

Track `signup_completed`, `search_submitted`, `event_viewed`, `event_saved`, `saved_events_viewed`, and outbound ticket-link clicks. Report signup-to-first-save conversion by cohort once at least one daily comparison snapshot exists.
