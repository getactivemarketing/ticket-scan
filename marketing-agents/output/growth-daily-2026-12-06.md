# Growth Daily — 2026-12-06

Source: live deployed admin API, pulled 2026-12-06. Counts are observed data, not estimates. Compared with the 2026-12-05 report where available. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this environment; equivalent lifecycle and behavioral frameworks were applied manually.

The product-status restriction is in force. This report makes no claims about price tracking, price history, price movement, price alerts, or buy-timing recommendations.

## User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 1 | 0.4% | 0 |
| Activated (has saved event) | 158 | 56.6% | 0 |
| Active (visited in 7 days) | n/a | n/a | Not measurable: no last-login or last-seen timestamp is exposed |
| At-risk (no visit 7–14d) | n/a | n/a | Not measurable |
| Churned (no visit 14d+) | n/a | n/a | Not measurable |

Context: 279 total users, 261 saved-event records, 121 users with zero saved events, 36 favorites, and 8 active newsletter subscribers. “Activated” means at least one saved event; it does not prove recent activity.

## Activation Gap

- **1** user is in the rolling last-seven-day signup cohort and has 0 saved events (**100% of that cohort**).
- The API exposes signup and saved-event counts, but not searches, result views, empty-result states, CTA clicks, onboarding completion, or bounce. The reason for the gap is therefore **not determinable**.
- CRO handoff: [cro-growth-handoff-2026-12-06.md](cro-growth-handoff-2026-12-06.md)

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed** among the current subscriber records. The endpoint exposes current state, not a complete unsubscribe event stream, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **n/a**. Visit recency is not stored.
- Alert-fatigue candidates: **n/a**. Alert delivery and click telemetry are not exposed; the alerts endpoint returned 0 records.
- Drip status: **0 recorded sends**; `/api/admin/drip-stats` returned 20 pending users, all with `last_email_sent: 0` in the returned window.

## Churn Intervention

No messages were sent or queued. The current API has no safe lifecycle-email queue, consent segmentation, suppression check, or last-seen field. Compliant drafts are in [growth-churn-interventions-2026-12-06.md](growth-churn-interventions-2026-12-06.md).

| Tier | Eligible cohort | Count today | Send timing |
|---|---|---:|---|
| Gentle nudge | 7–10 days inactive | n/a | Hold until visit tracking and consent checks exist |
| Value reminder | 10–14 days inactive | n/a | Hold until inactivity and email engagement are verifiable |
| Win-back | 14+ days inactive | n/a | Hold until inactivity, consent, suppression, and delivery logging exist |

## Actions Triggered

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- Public posts: **0**
- `/api/admin/drip-run`: **not called**; it can send to real users and its backlog lacks the controls needed for a targeted intervention.

## Psychology-Driven Optimization

**Principle:** endowment effect, reinforced by commitment and consistency.

**Where:** the successful-search event card and the empty saved-events state.

**Exact UX change:**

> Save this event so it’s ready when you are. We’ll keep the date, venue, onsale details, venue guidance, and official ticket links together in your saved events.

Button: **Save this event**

Empty state: **Your first saved event is one search away — try a team, artist, venue, or city.**

Expected impact: make ownership concrete and give new users one clear next action. Measure signup-to-first-save conversion, first-session saves, and return visits; do not claim an uplift percentage until those events are instrumented. Full recommendation: [psychology-optimization-2026-12-06.md](psychology-optimization-2026-12-06.md)

## Handoffs

- **CRO Agent:** [cro-growth-handoff-2026-12-06.md](cro-growth-handoff-2026-12-06.md) — one new signup remains unactivated; improve and instrument the post-signup save path.
- **Email Agent:** [growth-churn-interventions-2026-12-06.md](growth-churn-interventions-2026-12-06.md) — compliant drafts, blocked pending last-seen, consent/suppression, and delivery telemetry.

## Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or equivalent activity events.
2. Add email delivery, open, click, and unsubscribe attribution.
3. Add an idempotent lifecycle-email queue with consent and suppression checks.
4. Keep price-related lifecycle copy disabled until the product-status restriction is lifted.
5. Store daily metric snapshots so “vs yesterday” is evidence-based.
