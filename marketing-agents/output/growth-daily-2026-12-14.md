## Growth Daily — 2026-12-14

Snapshot pulled from the production admin API on 2026-12-14. The requested
`churn-prevention` and `marketing-psychology` skills are not installed in this
environment; equivalent retention and persuasion frameworks were applied
manually. Product-status restrictions are in force: this report does not claim
price tracking, price history, alerts, price movement, or buy/wait guidance.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 2 | 0.7% | N/A — no prior verified daily snapshot |
| Activated (has saved event) | 159 | 56.4% | N/A — no prior verified daily snapshot |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Total registered users: **282**. Total saved-event rows: **262**, belonging to
**159** users. “Activated” means at least one saved event; it does not prove a
recent visit or ongoing engagement. The production `/api/admin/users` and
`/api/admin/watchlist` endpoints are paginated, so the totals above come from
the authoritative `/api/admin/stats` response.

### Activation Gap

- **1** of **2** users in the rolling 7-day signup cohort has 0 saved events.
- Cohort activation rate: **50.0%**; activation gap: **50.0%**.
- The API cannot distinguish “no interesting event found,” onboarding
  confusion, or an immediate bounce. Search history and onboarding completion
  are not exposed.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records
  returned are active; there is no complete unsubscribe-event history, so this
  is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **N/A**; no `last_login_at`, `last_seen_at`,
  or equivalent visit signal exists.
- Alert-fatigue candidates: **N/A**; `/api/admin/alerts` returned 0 records,
  and delivery/open/click telemetry is unavailable. No active alerts are
  reported by `/api/admin/stats`.
- Drip sends recorded: **0**. `/api/admin/drip-stats` returned an empty sent
  statistics array and 20 pending users in its capped preview.

### Actions Triggered

- Win-back emails queued: **0**. No approved lifecycle-email queue or scoped
  send endpoint exists.
- Re-engagement nudges sent: **0**.
- Send-ready intervention drafts: [growth-churn-interventions-2026-12-14.md](growth-churn-interventions-2026-12-14.md)
- Psychology recommendation: [psychology-optimization-2026-12-14.md](psychology-optimization-2026-12-14.md)

### Handoffs

- **CRO Agent:** [activation-gap-handoff-2026-12-14.md](activation-gap-handoff-2026-12-14.md)
  — one-user gap in the current rolling 7-day signup cohort.
- **Email Agent:** [growth-churn-interventions-2026-12-14.md](growth-churn-interventions-2026-12-14.md)
  — compliant drafts blocked pending consent, suppression, and delivery controls.

### Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or measured activity events so at-risk and
   churn segments can be computed.
2. Add an idempotent lifecycle-email queue with consent/suppression checks,
   audit logging, unsubscribe handling, and delivery outcomes.
3. Add open/click/unsubscribe attribution before judging retention copy.
4. Store daily metric snapshots so “vs Yesterday” is evidence-based.
