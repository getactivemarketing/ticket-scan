# TicketScan Growth & Retention — Week of 2026-12-25

## Executive decision

Prioritize measurable activation and seller-link attribution before referral rewards, subscriptions, or automated win-back. The best near-term product loop remains:

`sign up → find one event → save it → return for date, venue, onsale/presale details, and ticket links`

Keep discovery, saved events, venue guides, event timing, and ordinary outbound seller links free. Use affiliate revenue as the near-term monetization path. Do not market or monetize price tracking, price history, alerts, predictions, or buy-timing advice; those systems remain unavailable.

## Evidence snapshot

Source: `tracking-audit-2026-12-25.md`, `docs/HANDOFF.md`, current product-status rules, and prior weekly growth reports.

| Metric | Current | Interpretation |
|---|---:|---|
| Registered users | 284 | Verified live admin total |
| Saved-event rows | 265 | Saved rows, not price-tracked events |
| Users represented in recent watchlist audit | 161 | Directional saved-event reach |
| Active newsletter subscribers | 8 | Small owned audience |
| Recorded drip sends | 0 | Delivery/cron telemetry is not healthy |
| Pending users shown by drip endpoint | 20 | Endpoint preview is capped |
| Triggered alerts | 0 | Not a usable growth or engagement metric |
| Users churned 14d+ | N/A | No reliable `last_seen_at` or durable activity ledger |
| Win-back success rate | N/A | No delivery, open, click, or return telemetry |
| Signup/save/seller conversion | N/A | Events and UTM attribution are missing or unverified |

The latest audit also found GTM on sampled routes but no verified first-party events for signup, saved events, newsletters, onsale CTAs, or outbound seller clicks. Price-history rows are historical-only and must not be used in public copy or growth analysis.

## Churn analysis

True weekly churn cannot be calculated. Do not label users as churned or send automated win-back messages based on the current data. The product does not expose reliable last activity, active days, lifecycle events, email delivery outcomes, or return visits.

### Testable hypotheses

1. The largest loss is before first save. A saved-event row is the clearest available activation proxy, but the current admin data does not provide a cohort conversion rate.
2. Saved users need a concrete reason to return: event date, venue guidance, onsale/presale timing, or a seller link.
3. The drip campaign cannot currently prevent churn because successful sends are zero and delivery/suppression outcomes are not reported.
4. Users who save multiple events may be the best initial referral audience, but this must be tested rather than assumed.

### Prevention actions

1. Ship the guided first-save flow. Target: new users with zero saved events. Measure first save within 24 hours and time-to-save.
2. Add a saved-event return card showing event date, venue, verified venue-guide facts, onsale/presale timing when available, and one clear next action. Target: users with one or more saved events.
3. Repair lifecycle and conversion telemetry before changing email strategy. Target: all users and subscribers.
4. Add a quiet “find another event” path after a saved-event view so retention is not dependent on unavailable price features.

## Referral decision

Prepare an invite-only beta, but do not launch rewards until signup, first-save, referral attribution, fraud checks, and outbound-click events are measurable. Start with users who have at least two saved events. Reward useful participation with status or access to future discovery/venue features—not cash, discounts, alerts, price reports, or savings claims.

See `referral-program-2026-12-25.md`.

## Monetization decision

Affiliate-first now; subscriptions later; advertising last. Repair seller-link attribution, continue the TicketNetwork/CJ path, disclose affiliate relationships, and keep the core discovery loop free. Defer paid billing until a live paid benefit exists and activation is measurable. Defer display advertising until audience and seller conversion justify the attention cost.

See `pricing-monetization-2026-12-25.md`.

## Next feature launch

Launch the Saved-Event Starter Loop as an activation improvement, not as a pricing-data or paid feature. The launch should demonstrate a useful session from discovery through a saved event, venue context, and a seller link. Do not use the 2026 World Cup as an upcoming hook; it is past as of this report date.

See `launch-plan-saved-event-loop-2026-12-25.md`.

## Paywall decision

Do not ship a paywall this week. A paywall would add friction before the funnel is measurable and would create pressure to sell unavailable functionality. Prepare only a future contextual upgrade surface around a genuinely live organization or convenience feature.

See `paywall-upgrade-flow-2026-12-25.md`.

## Cross-agent handoffs

- Email: `win-back-sequence-2026-12-25.md`; draft only until consent, delivery, suppression, and return telemetry are verified.
- CRO: `onboarding-improvements-2026-12-25.md`; implement and instrument the first-save path.
- Content: `launch-content-requests-2026-12-25.md`; use only verified event, venue, onsale/presale, and general checkout guidance.
- Social: `launch-social-plan-2026-12-25.md`; use UTMs once persistence exists and avoid unsupported product claims.
- Product/engineering: implement the event contract and durable activity model described in the 12/25 tracking audit.

## Decision gates

1. No automated win-back until consent, suppression, delivery, unsubscribe, bounce, and return checks pass.
2. No referral rewards until attribution is server-side, idempotent, and self-referral-resistant.
3. No premium billing until the free activation loop is measurable and the paid benefit is live.
4. No public copy may imply price monitoring, price history, price alerts, predictions, or buy/wait/hold guidance.

