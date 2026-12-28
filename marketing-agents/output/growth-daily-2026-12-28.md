# Growth Daily — 2026-12-28

Snapshot pulled from the deployed admin API on 2026-12-28. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; their frameworks were applied manually. Product-status restrictions are applied throughout: no price-tracking, price-history, alert, price-movement, or buy/wait claims appear in public-facing copy.

## User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| Total users | 284 | 100.0% | 0 |
| New (last 7 days) | 0 | 0.0% | 0 |
| Activated (has ≥1 saved event) | 161 | 56.7% | 0 |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Platform totals: **265 saved-event rows**, **36 favorites**, **8 active newsletter subscribers**, **0 active target-price alerts**, and **0 triggered alerts**. “Activated” means a user has at least one saved event; it does not prove recent engagement.

The API still exposes signup, saved-event, and newsletter-subscription activity, but no `last_login_at`, `last_seen_at`, session, email-open, email-click, or unsubscribe-event field. Visit-based health segments are therefore not computable. Signup age is not used as an engagement proxy.

## Activation Gap

- **0** users signed up in the last 7 days with zero saved events.
- This is a zero-sized cohort because there were **0 signups** in the window, not proof that onboarding is healthy.
- Lifetime baseline: **161 / 284 users (56.7%)** have at least one saved event; **123 / 284 (43.3%)** have none.
- Reasons for non-activation are not determinable: search, onboarding-step, bounce, and first-value events are not exposed.

**CRO handoff:** no new-user activation cohort exists today. Preserve the 56.7% baseline and instrument `signup → first search → saved event → second saved event`. Use “saved an event” as the activation milestone while price tracking is down.

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint returned 8 active rows and no inactive rows, but it is not an unsubscribe-event stream.
- Users entering at-risk today: **N/A** — no visit timestamp.
- Alert-fatigue candidates: **N/A** — delivery and click telemetry are unavailable; the alerts endpoint returned an empty list and the platform reports 0 triggered alerts.
- Drip emails recorded: **0**. `/api/admin/drip-stats` returned no sent-stat rows; **20** users remain pending, all with `last_email_sent: 0`, including users beyond every documented drip threshold.

## Churn Intervention

No emails were sent or queued. There is no dedicated win-back send endpoint, no measurable visit-based eligibility, and the drip path has zero recorded sends. Manually triggering the drip runner could send an unintended backlog to real inboxes, so it was not triggered.

Compliant Tier 1–3 drafts are in [growth-churn-interventions-2026-12-28.md](growth-churn-interventions-2026-12-28.md). They use saved-event, onsale, venue-guide, and ticket-buying-safety value only; they do not mention price movement, price alerts, price history, or buy signals.

## Psychology-Driven Micro-Optimization

**Principle:** Endowment effect, reinforced by commitment and consistency.

**Where:** Empty watchlist state and the confirmation shown after the first saved event.

**Exact copy / UX change:**

Empty state:

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

After first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

**Expected impact:** Low-risk improvement to first-value clarity and second-save behavior. It creates ownership without implying that TicketScan tracks prices or sends alerts. Instrument `watchlist_empty_view`, `watchlist_added`, and `watchlist_second_add`; do not project a lift until traffic supports measurement.

## Actions Triggered

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- CRO handoff: [growth-cro-handoff-2026-12-28.md](growth-cro-handoff-2026-12-28.md).
- Email handoff: [growth-churn-interventions-2026-12-28.md](growth-churn-interventions-2026-12-28.md).
- Engineering follow-up: add privacy-safe `last_seen_at` or activity events, and repair/verify the drip sender before any backlog send.

## Sources

- `/api/admin/stats`: 284 users, 265 saved-event rows, 36 favorites, 8 active subscribers, 0 active alerts, 0 triggered alerts.
- `/api/admin/users?limit=10000`: 284 users; 161 with at least one saved event; 0 signups in the last seven days.
- `/api/admin/drip-stats`: 0 sent-stat rows; 20 pending users; all have `last_email_sent: 0`.
- `/api/admin/alerts?limit=10000`: empty result.
- `/api/admin/newsletter?limit=10000`: 8 active rows, 0 inactive rows.
- `/api/admin/activity`: recent saved-event and signup activity is available, but no login or visit stream.
