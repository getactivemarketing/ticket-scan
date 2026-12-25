# Paywall & Upgrade Flow Specification — 2026-12-25

## Decision

Do not ship a paywall this week. Activation is not measurable, billing is not established, and the most obvious premium concepts are unavailable. Prepare the flow only for a future live organization or convenience benefit.

## Future touchpoints

### 1. Free saved-event limit

- Trigger: user reaches a future, explicitly chosen free limit.
- Copy: “Keep your events organized in one place.”
- Design: inline limit card with “See plans” and “Continue browsing.”
- Guardrail: never block basic discovery, venue guides, event timing, or seller links.

### 2. Live premium organization feature

- Trigger: user selects a paid export, grouping, or organization feature.
- Copy: “Bring your saved events together with [specific live benefit].”
- Design: contextual modal with preview and dismiss option.
- Guardrail: the benefit must exist before it is named or sold.

### 3. Post-value upgrade prompt

- Trigger: user has saved at least two events and returned at least once.
- Copy: “You’ve built a shortlist. See how the paid plan can make it easier to manage.”
- Design: one-time inline banner, not an interruptive modal.

## Required gates

- Billing, entitlement, cancellation, refund, and support paths are live.
- Instrument impression, click, checkout start, purchase, cancellation, and error.
- Show monthly and annual prices only when final prices and savings are accurate.
- A/B test only after first-save and return metrics are reliable.

