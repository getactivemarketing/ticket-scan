# TicketScan Growth & Retention — Week of 2026-12-11

## Executive decision

Prioritize measurable activation before referral rewards, premium billing, or broad win-back. The immediate job is to move a new account to one saved event and then give that user a useful return path: onsale/presale timing, venue guidance, and a seller link. Keep discovery and saved-event utility free. Do not market or monetize price history, price alerts, price predictions, or buy-timing advice while those systems are unavailable.

The requested `churn-prevention`, `referral-program`, `pricing-strategy`, `launch-strategy`, `paywall-upgrade-cro`, and `marketing-psychology` skills are not installed in this runtime; equivalent evidence-based frameworks were applied manually.

## Evidence snapshot

Source: 2026-12-11 analytics/growth dashboards, customer-behavior report, tracking audit, deployed admin data, and `docs/HANDOFF.md`.

| Metric | Current | Interpretation |
|---|---:|---|
| Registered users | 282 | Verified platform total |
| Users with ≥1 saved event | 159 (56.4%) | Activation proxy, not recent activity |
| Users with 0 saved events | 123 (43.6%) | Largest known activation opportunity |
| New users, rolling 7 days | 3 | Very low-volume cohort |
| New users with a saved event | 1 of 3 (33.3%) | Directional only; do not generalize |
| Saved-event rows | 262 | Saved rows, not price-tracked events |
| Active newsletter subscribers | 8 | Small owned audience |
| Drip sends recorded | 0 | Delivery/telemetry requires repair |
| Drip users shown as pending | 20 | Endpoint preview is capped |
| Users churned 14d+ | N/A | No `last_seen_at` or durable activity ledger |
| Win-back success rate | N/A | No delivery, open, click, or return telemetry |

## Churn analysis

True churn cannot be calculated this week. The product does not expose last visit, last action, active days, email opens/clicks, or a complete lifecycle-event stream. Therefore no user is labeled churned, no win-back email is queued, and no pattern is presented as a churn statistic.

### Churn hypotheses to test

1. The largest retention loss occurs before first save: 123 registered users have no saved event.
2. Users who save need a return reason tied to an event date, onsale/presale timing, venue information, or a seller link.
3. The drip pipeline cannot currently prevent churn because it reports zero sends and lacks delivery outcomes.

### Prevention actions

1. Add a single-path “Find and save one event” onboarding step. Target: new users with zero saved events. Success: signup-to-first-save rate and median time-to-save.
2. Add a saved-event return card with date, venue, onsale/presale information when available, and a clear next action. Target: users with one or more saved rows. Success: saved-event revisit and seller-link clicks.
3. Repair consent, delivery, and lifecycle telemetry before sending automated win-back. Target: all lifecycle email. Success: sent/delivered/open/click/unsubscribe/bounce and return-visit reporting.

## Referral recommendation

Build a small invite-only beta after first-save and outbound-click instrumentation exists. Start with users who have at least two saved events; reward useful participation with a Scout badge and early access to future discovery/venue features. Do not promise cash, premium price tools, alerts, or price reports. See [referral-program-2026-12-11.md](referral-program-2026-12-11.md).

## Monetization recommendation

Affiliate-first, premium later, advertising last. Repair and measure seller-link attribution, continue the TicketNetwork/CJ investigation, and keep discovery, saved events, onsale/presale information, venue guides, and outbound links free. Do not create a paywall around unavailable features. See [pricing-monetization-2026-12-11.md](pricing-monetization-2026-12-11.md).

## Next feature launch

Launch the saved-event starter loop as an activation improvement, not a new paid feature: signup → find event → save → see event date/venue/onsale details → visit seller link. See [launch-plan-saved-event-loop-2026-12-11.md](launch-plan-saved-event-loop-2026-12-11.md).

## Cross-agent handoffs

- Email: [win-back-sequence-2026-12-11.md](win-back-sequence-2026-12-11.md). Copy is draft-only until consent and delivery instrumentation are verified.
- CRO: [onboarding-improvements-2026-12-11.md](onboarding-improvements-2026-12-11.md).
- Content: [launch-content-requests-2026-12-11.md](launch-content-requests-2026-12-11.md).
- Social: [launch-social-plan-2026-12-11.md](launch-social-plan-2026-12-11.md).
- Product/engineering: add the event contract in the tracking audit and a durable `last_seen_at`/user-event model.

## Decision gates

1. No automated win-back until consent, suppression, delivery, and unsubscribe checks pass.
2. No referral rewards until attribution is server-side, idempotent, and self-referral resistant.
3. No premium billing until the free activation loop is measurable and the paid value is actually available.

