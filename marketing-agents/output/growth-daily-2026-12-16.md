# Growth Daily — 2026-12-16

## User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 1 | 0.4% | Not available from prior snapshot |
| Activated (has watchlist) | 159 | 56.4% | Not available from prior snapshot |
| Active (visited in 7 days) | N/A | N/A | API has no last-login or visit field |
| At-risk (no visit 7–14d) | N/A | N/A | Cannot calculate without visit telemetry |
| Churned (no visit 14d+) | N/A | N/A | Cannot calculate without visit telemetry |

Snapshot source: live admin API at 2026-12-16. Total users: 282. Total watchlist items: 262. The API's user list reports whether a user has watchlist items, but it does not report visits or last login.

## Activation Gap

- 1 user signed up in the last 7 days.
- 0 of those users had 0 watchlist items.
- Activation gap: 0 users (0% of new users).
- 123 total users currently have 0 watchlist items (43.6% of all users).
- Top reason: not determinable from current telemetry. Add onboarding-step and search-to-watchlist events before inferring intent.

## Churn Signals

- Unsubscribes today: 0 observed. The newsletter endpoint returned 8 active subscribers and no unsubscribed records; this is an observed count, not proof that unsubscribe events are fully instrumented.
- Users entering at-risk today: N/A; no visit timestamps.
- Alert-fatigue candidates: 0 based on available data. The API returned 0 triggered alerts and the product-status file says price tracking and price alerts are currently down. Do not interpret this as healthy engagement.
- Active target-price alerts: 0.

## Actions Triggered

- Win-back emails queued: 0. No targeted-email queue endpoint exists, and no emails were sent automatically.
- Re-engagement nudges sent: 0.
- Safe intervention drafts are in `growth-churn-interventions-2026-12-16.md` for Email Agent review.

## Psychology-Driven Optimization

**Principle:** Commitment and consistency, with ownership framing.

**Where:** Watchlist empty state and the post-signup onboarding handoff.

**Exact copy/UX change:**

> Your watchlist is empty — save an event to keep the details handy.
> We’ll show the event date, venue, onsale timing, and official places to buy.
> [Find an event]

Use a single first step (“Find an event”), then return the user to their named watchlist after saving. Do not promise price tracking, alerts, or price changes.

**Expected impact:** More first-session users should complete the first meaningful action, improving signup-to-watchlist activation. Measure `onboarding_view`, `event_search`, `watchlist_add`, and `outbound_ticket_click` by cohort; establish a baseline before estimating lift.

## Handoff

- CRO Agent: 123 users have no watchlist item; the newest 7-day cohort has no activation gap. Instrument the onboarding funnel before changing the entire flow.
- Email Agent: use the three safe drafts in the companion file. Personalize with saved event names, venue guides, and onsale dates only.
- Engineering: add `last_seen_at` or equivalent visit telemetry, unsubscribe-event logging, email delivery/click events, and a reviewed targeted-email queue before future churn interventions are automated.

