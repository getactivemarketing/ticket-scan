# Paywall & Upgrade Flow — Deferred Specification — 2026-12-11

## Current decision

Do not activate a paywall this week. The current product is free, the audience is small, the activation funnel is not fully instrumented, and the proposed premium features include unavailable pricing functionality.

## Future eligibility gate

Revisit after: (1) signup-to-save and seller clicks are measured, (2) delivery/consent telemetry works, (3) a real paid feature is shipped, and (4) at least one cohort shows repeat use without a paywall.

## Approved future touchpoints

### After first value

Trigger: user saves an event and views its saved-event detail.

Copy: “You’ve saved your event. Keep your event list organized with TicketScan Plus.”

Design: dismissible inline card, never a blocking modal. Show a short benefit list and annual price only after pricing is validated.

### At a real free limit

Trigger: user reaches a documented, enforced limit on a live feature.

Copy: “You’ve reached the free saved-event limit. Plus keeps more events in one place.”

Design: inline explanation with “See Plus” and “Continue free” actions. No dark patterns.

### Feature detail page

Trigger: user opens a live paid feature.

Copy must name the actual feature, price, renewal terms, cancellation path, and what remains free.

## Forbidden touchpoints

Do not gate event search, venue guides, onsale/presale details, ordinary seller links, or any unavailable price history, alerts, predictions, or buy-timing features.

## Experiment plan

Test one inline card against no card with randomized exposure. Primary metric: paid conversion after the feature is real. Guardrails: activation, seller clicks, support contacts, refunds, and unsubscribes. Do not infer willingness to pay from clicks alone.

