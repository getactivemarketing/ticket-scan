# Psychology optimization — 2026-12-11

## Recommendation: commitment and consistency

**Where:** Search results and the first saved-event confirmation state.

**Exact UX change:** After a user saves an event, show a small progress cue:

> **1 step done:** Event saved. Next: check the date, venue, and where to buy.

Use a neutral “Your saved events” label and a single link to the saved-events page. Do not frame the next step as setting a price alert or imply that TicketScan will monitor prices.

**Why this fits today’s data:** Only 1 of the 3 newest users saved an event. The largest measurable leak is the first saved-event action, so a completion cue should reinforce the behavior that defines activation without promising unavailable retention features.

**Expected impact:** Directional hypothesis: improve signup-to-first-save completion by reducing uncertainty immediately after the first meaningful action. Instrument `signup_completed`, `event_saved`, `saved_events_viewed`, and outbound ticket-link clicks before calling it a lift; current production telemetry cannot measure conversion impact.
