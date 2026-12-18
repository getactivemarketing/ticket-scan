## Psychology-driven optimization — 2026-12-18

**Principle:** Commitment and consistency, reinforced by the endowment effect.

**Where:** Empty watchlist state immediately after signup.

**Exact copy/UX change:**

> Your watchlist is empty — save an event to keep the details handy.
> We’ll show the event date, venue, onsale timing, and official places to buy.
> **[Find an event]**

After the first save, change the confirmation to:

> Saved to **your watchlist**. **[View my watchlist]**

Use one clear next action, return the user to their named watchlist after the
save, and avoid promising price tracking or alerts.

**Expected impact:** More new users should complete the first meaningful action,
improving signup-to-saved-event activation and the likelihood of a return visit.
Measure `onboarding_view`, `event_search`, `watchlist_add`, and
`outbound_ticket_click` by signup cohort; establish a baseline before claiming
lift.
