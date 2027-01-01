# Growth Daily — 2027-01-01

Snapshot pulled from the deployed admin API on 2027-01-01. Product-status restrictions are applied throughout: no public copy claims price tracking, price history, price movement, alerts, or buy timing.

The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; equivalent retention and behavioral-principle analysis was applied manually.

## User Health

| Segment | Count | % of Total | vs prior available snapshot (2026-12-29) |
|---|---:|---:|---:|
| Total users | 285 | 100.0% | +1 |
| New (last 7 days) | 1 | 0.4% | +1 |
| Activated (has ≥1 saved event) | 161 | 56.5% | 0 |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Platform totals: **265 saved-event rows**, **36 favorites**, **8 active newsletter subscribers**, **0 active target-price alerts**, and **0 triggered alerts**. “Activated” means a user has at least one saved event; it does not prove recent engagement.

The admin API exposes signup, saved-event, and newsletter-subscription activity, but no `last_login_at`, `last_seen_at`, session, email-open, email-click, or unsubscribe-event field. Visit-based health segments are not computable and are not estimated.

## Activation Gap

- **1** user signed up in the last 7 days with zero saved events.
- The identifiable activation-gap user is the 2026-12-31 signup; no personal email is repeated in this report.
- Lifetime baseline: **161 / 285 users (56.5%)** have at least one saved event; **124 / 285 (43.5%)** have none.
- Top reason is not determinable: search, onboarding-step, bounce, and first-value events are not exposed.

**CRO handoff:** see [growth-activation-handoff-2027-01-01.md](cro/growth-activation-handoff-2027-01-01.md). Preserve the lifetime baseline and instrument `signup → first search → saved event → second saved event`.

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint returned 8 active rows and no inactive rows, but it is not an unsubscribe-event stream.
- Users entering at-risk today: **N/A** — no visit timestamp.
- Alert-fatigue candidates: **N/A** — delivery and click telemetry are unavailable. The alerts endpoint is empty and the platform reports 0 triggered alerts; neither proves engagement.
- Drip emails recorded: **0**. `/api/admin/drip-stats` returned no sent-stat rows; **18** users are at least 14 days old and **13** are at least 30 days old among the 20 pending users returned by the API.

## Churn Intervention

No emails were sent or queued. There is no dedicated win-back send endpoint, no measurable visit-based eligibility, and the existing drip sender has zero recorded sends. Manually triggering it could send an unintended backlog to real inboxes, so it was not triggered.

Safe Tier 1–3 drafts are in [churn-interventions-2027-01-01.md](email/churn-interventions-2027-01-01.md). They use saved-event, onsale, venue-guide, and ticket-buying-safety value only.

## Psychology-Driven Micro-Optimization

**Principle:** Endowment effect, reinforced by commitment and consistency.

**Where:** Empty watchlist state and the confirmation shown after the first saved event.

**Exact copy / UX change:**

Empty state:

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

After first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

**Expected impact:** Low-risk improvement to first-value clarity and second-save behavior. Instrument `watchlist_empty_view`, `watchlist_added`, and `watchlist_second_add`; do not project a lift until traffic supports measurement. Full recommendation: [psychology-optimization-2027-01-01.md](psychology-optimization-2027-01-01.md).

## Actions Triggered

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- CRO handoff: [growth-activation-handoff-2027-01-01.md](cro/growth-activation-handoff-2027-01-01.md)
- Email handoff: [churn-interventions-2027-01-01.md](email/churn-interventions-2027-01-01.md)
- Engineering follow-up: add privacy-safe `last_seen_at` or activity events; repair and verify the drip sender before any backlog send.

## Sources

- `/api/admin/stats`: 285 users, 265 saved-event rows, 36 favorites, 8 active subscribers, 0 active alerts, 0 triggered alerts.
- `/api/admin/users?limit=10000`: 285 users; 161 with at least one saved event; 1 signup in the last seven days; that user has 0 saved events.
- `/api/admin/drip-stats`: 0 sent-stat rows; 20 pending users; 18 pending at 14+ days; 13 pending at 30+ days.
- `/api/admin/alerts?limit=10000`: empty result.
- `/api/admin/newsletter?limit=10000`: 8 active rows, 0 inactive rows.
- `/api/admin/activity`: recent saved-event and signup activity is available, but no login or visit stream.
