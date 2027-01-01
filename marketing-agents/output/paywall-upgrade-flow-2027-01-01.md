# Paywall & Upgrade Flow Specification — 2027-01-01

## Decision

Do not ship a paywall this week. Activation is not measurable, billing is not established, and the obvious pricing-related premium concepts are unavailable.

## Future touchpoints

### 1. Saved-event organization limit

- Trigger: a future, explicitly chosen free limit is reached.
- Copy: “Keep your events organized in one place.”
- Design: inline card with “See plans” and “Continue browsing.”
- Guardrail: never block discovery, venue guides, event timing, or seller links.

### 2. Live export or grouping feature

- Trigger: user selects the live paid feature.
- Copy: “Bring your saved events together with [specific live benefit].”
- Design: contextual preview modal with dismiss option.

### 3. Post-value prompt

- Trigger: two saved events plus one measured return visit.
- Copy: “You’ve built a shortlist. See how the paid plan can make it easier to manage.”
- Design: one-time inline banner, not an interruptive modal.

## Required gates

Billing, entitlements, cancellation, refunds, support, impression/click/checkout/purchase/cancellation/error events, and accurate monthly/annual pricing must be live first.
