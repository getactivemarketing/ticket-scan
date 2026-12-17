# Psychology Optimization — 2026-12-17

## Principle

Endowment effect, supported by commitment and consistency.

## Placement

Empty watchlist state, first-save confirmation, and the returning-user dashboard.

## Copy and UX

Empty state:

> Your watchlist is empty — save an event to keep the useful details handy. We’ll show the date, venue, onsale timing, and official places to buy.

CTA: **Find an event**

Post-save confirmation:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Review the event details, venue guide, and buying links whenever you’re ready. You can remove it anytime.

Primary CTA: **Review your saved event**. Secondary CTA: **Find another event**.

## Why this fits TicketScan

It makes the saved item tangible without implying that TicketScan monitors prices or sends alerts. “Your” creates ownership; “remove it anytime” lowers commitment anxiety; the named event gives the user a concrete next action.

## Expected impact and measurement

Hypothesis: improve signup-to-first-save completion and first-save-to-return visits. Measure `onboarding_view`, `event_search`, `watchlist_add`, `watchlist_view`, and `outbound_ticket_click`, with a holdout and a pre-change baseline. Estimate lift only after instrumentation is live.
