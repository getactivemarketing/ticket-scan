# TicketScan Growth & Retention — Week of 2026-12-18

## Executive decision

Prioritize activation and measurement before referral rewards, subscriptions, or automated win-back. The best next loop is: sign up → find one event → save it → return for date, venue, onsale/presale details, and seller links.

Keep discovery, saved events, venue guides, and outbound ticket links free. Use affiliate revenue as the near-term monetization path. Do not market or monetize price tracking, price history, price alerts, predictions, or buy-timing advice; those systems remain unavailable.

The requested specialist skills were not installed in this runtime, so this report uses the project handoff, product-status file, prior growth reports, and the 2026-12-18 analytics dashboard.

## Evidence snapshot

| Metric | Current | Interpretation |
|---|---:|---|
| Registered users | 283 | Verified total as of 2026-12-18 |
| Watchlist rows | 263 | Saved-event rows; not price-tracked events |
| Active newsletter subscribers | 8 | Small owned audience |
| New signups, last 24h | 1 | Low-volume movement |
| Watchlist additions, last 24h | 1 | Low-volume movement |
| Drip sends recorded | 0 | Delivery/cron telemetry still needs repair |
| Users churned 14d+ | N/A | No reliable `last_seen_at` or durable activity ledger |
| Win-back success rate | N/A | No delivery, open, click, or return telemetry |
| Traffic/source conversion | N/A | No usable event or UTM aggregation |

The 2026-12-18 dashboard reports one signup and one saved-event addition in the rolling 24-hour window, but the sample is too small for a trend claim. Price-history rows are stale and must not be used for growth or public copy.

## Churn analysis

True weekly churn cannot be calculated. The API does not expose reliable last activity, active days, email opens/clicks, or a complete lifecycle event stream. No users should be labeled churned and no automatic win-back should be sent until those fields exist.

### Testable hypotheses

1. The largest retention loss occurs before the first saved event.
2. A saved event needs a concrete return reason: event date, venue guide, onsale/presale timing, or seller link.
3. The drip sequence cannot currently prevent churn because zero sends are recorded and 20 users remain pending in the admin preview.

### Prevention actions

1. Ship the guided first-save flow. Target: new users with zero saved events. Measure first save within 24 hours.
2. Add a saved-event return card with date, venue, onsale/presale information when available, and a next action. Target: users with one or more saved rows.
3. Repair consent, delivery, suppression, and lifecycle telemetry before changing win-back copy.

## Referral decision

Prepare an invite-only beta, but do not launch it until signup, first-save, referral attribution, and outbound-click events are measurable. Start with users who have at least two saved events. Reward status or access to future discovery/venue features—not cash, discounts, alerts, or unavailable pricing tools.

See [referral-program-2026-12-18.md](referral-program-2026-12-18.md).

## Monetization decision

Use affiliate-first monetization now: repair seller-link attribution, continue the TicketNetwork/CJ path, and keep core discovery free. Defer subscriptions until there is a measured activation loop and a live paid benefit. Defer display advertising until audience and seller conversion justify the attention cost.

See [pricing-monetization-2026-12-18.md](pricing-monetization-2026-12-18.md).

## Next feature launch

Launch the Saved-Event Starter Loop as an activation improvement, not a paid or pricing-data launch. On 2026-12-18, the World Cup 2026 tournament is past, so it should not be used as an upcoming launch hook.

See [launch-plan-saved-event-loop-2026-12-18.md](launch-plan-saved-event-loop-2026-12-18.md).

## Handoffs

- Email: [win-back-sequence-2026-12-18.md](win-back-sequence-2026-12-18.md). Draft only until lifecycle instrumentation is fixed.
- CRO: [onboarding-improvements-2026-12-18.md](onboarding-improvements-2026-12-18.md).
- Content: [launch-content-requests-2026-12-18.md](launch-content-requests-2026-12-18.md).
- Social: [launch-social-plan-2026-12-18.md](launch-social-plan-2026-12-18.md).
- Product/engineering: add privacy-safe funnel events, UTM persistence, `last_seen_at`, email outcomes, and outbound seller-click attribution.

## Decision gates

1. No automated win-back until consent, suppression, delivery, and unsubscribe checks pass.
2. No referral rewards until server-side, idempotent, self-referral-resistant attribution exists.
3. No premium billing until the free activation loop is measurable and the paid benefit is live.
