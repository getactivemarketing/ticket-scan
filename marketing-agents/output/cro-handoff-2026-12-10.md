# CRO Handoff — 2026-12-10

## Finding

The production API reports 3 users in its last-7-day signup window. Only 1 has a saved event, so the observed first-action activation rate is **33.3%** and the activation gap is **2 users**. This is a small cohort and should be treated as directional, not a benchmark.

## Recommended onboarding change

Make “save one event” the first explicit post-signup action, with a concrete explanation of what saving does:

> Save an event so its date, venue, onsale details, seating guide, and ticket links are ready when you are.

Primary button: **Find an event to save**

After the first save, show a compact confirmation:

> Saved. You can come back here for the event details and official ticket links.

Do not mention price tracking, alerts, price history, or a buy recommendation.

## Instrumentation needed

Record privacy-safe events for: signup complete, search submitted, event result viewed, save-event click, first saved event, saved-events page viewed, onsale-details click, outbound ticket-link click, return session, unsubscribe, and suppression.

## Test

Compare current onboarding against the save-first copy using signup-to-first-save conversion, first-session save rate, seven-day return rate, and outbound ticket-link click. Establish a baseline before claiming an uplift.
