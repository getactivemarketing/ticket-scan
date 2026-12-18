# Paywall & Upgrade Flow Specification — 2026-12-18

## Decision

Do not ship a paywall this week. The product is free, activation is not yet measurable, and the proposed pricing features are unavailable. Prepare the flow only so it can be tested after a real paid benefit exists.

## Future touchpoints

### 1. Free saved-event limit

- Trigger: user reaches a future, explicitly chosen free limit.
- Copy: “Keep your events organized in one place.”
- Design: inline limit card with “See plans” and “Continue browsing.”
- Pricing: monthly and annual options; show annual savings only when legally and mathematically accurate.

### 2. Premium organization feature

- Trigger: user selects a paid organization/export feature.
- Copy: “Bring your saved events together with [specific live benefit].”
- Design: contextual modal with preview and dismiss option.
- Guardrail: never substitute unavailable price data or alerts as the benefit.

### 3. Post-value upgrade prompt

- Trigger: user has saved at least two events and returned at least once.
- Copy: “You’ve built a shortlist. See how the paid plan can make it easier to manage.”
- Design: one-time inline banner, not an interruptive modal.

## Required gates

- Billing, entitlement, cancellation, refund, and support paths are live.
- Event instrumentation records impression, click, checkout start, purchase, cancellation, and error.
- No user is blocked from basic discovery, venue guides, onsale/presale information, or ordinary seller links.
- A/B test only after first-save and return metrics are reliable.
