## Growth Daily — 2026-12-20

Snapshot pulled from the production admin API on 2026-12-20. The requested
`churn-prevention` and `marketing-psychology` skills are not installed in this
workspace; equivalent retention and behavior-design guidance was applied
manually. Product-status restrictions are in force: this report does not
claim price tracking, price history, alerts, price movement, or buy/wait
guidance.

### User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 2 | 0.7% | 0 (from 2) |
| Activated (has saved event) | 161 | 56.7% | 0 (from 161) |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Total registered users: **284**. Total saved-event rows: **264**. “Activated”
means a user has at least one saved event; it does not prove a recent visit or
ongoing engagement. The rolling cohort uses the API’s current seven-day window.

### Activation Gap

- **0 of 2** users signed up in the last 7 days with 0 saved-event rows.
- Cohort activation rate: **100.0%**; activation gap: **0.0%**.
- **123 of 284 users (43.3%)** have no saved event overall. This is the larger
  onboarding opportunity, but it is not a churn measure.
- The API cannot distinguish “no interesting event found,” onboarding
  confusion, or an immediate bounce. Search history and onboarding completion
  are not exposed.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records
  returned are active; the API does not expose a complete unsubscribe-event
  stream, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **N/A**; no `last_login_at`, `last_seen_at`,
  or equivalent visit signal exists.
- Alert-fatigue candidates: **0 recorded**, but this is not a healthy-engagement
  signal: `/api/admin/alerts` returned 0 rows, `/api/admin/stats` reports 0
  active alerts, and product status says price tracking/alerts are down.
- Drip sends recorded: **0**; `/api/admin/drip-stats` returned an empty sent
  statistics array and 20 pending users in its capped preview, 18 of whom are
  at least three days past signup.

### Actions Triggered

- Win-back emails queued: **0**. No approved lifecycle-email queue or scoped
  send endpoint exists, and visit recency cannot identify recipients safely.
- Re-engagement nudges sent: **0**.
- Send-ready intervention drafts: [growth-churn-interventions-2026-12-20.md](email/growth-churn-interventions-2026-12-20.md)
- Psychology recommendation: [psychology-optimization-2026-12-20.md](psychology-optimization-2026-12-20.md)

### Handoffs

- **CRO Agent:** [activation-gap-handoff-2026-12-20.md](cro/activation-gap-handoff-2026-12-20.md)
  — the current seven-day cohort is fully activated, while 123 existing users
  have no saved event.
- **Email Agent:** [growth-churn-interventions-2026-12-20.md](email/growth-churn-interventions-2026-12-20.md)
  — compliant drafts are prepared, but sending is blocked pending activity
  signals, consent/suppression checks, and delivery telemetry.

### Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or measured activity events so at-risk and
   churn segments can be computed.
2. Add an idempotent lifecycle-email queue with consent/suppression checks,
   audit logging, unsubscribe handling, and delivery outcomes.
3. Add open/click/unsubscribe attribution before judging retention copy.
4. Store daily metric snapshots so “vs Yesterday” remains evidence-based.
