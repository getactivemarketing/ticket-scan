## Growth Daily — 2026-12-12

Snapshot pulled from the production admin API on 2026-12-12. The requested
`churn-prevention` and `marketing-psychology` skills are not installed in this
environment; equivalent frameworks were applied manually. Product-status
restrictions are in force: this report does not claim price tracking, price
history, alerts, price movement, or buy/wait guidance.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 3 | 1.1% | N/A — no 2026-12-11 snapshot |
| Activated (has saved event) | 159 | 56.4% | N/A — no 2026-12-11 snapshot |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Total registered users: **282**. Total saved-event rows: **262**, belonging to
**159** users. “Activated” means a user has at least one saved event; it does
not prove a recent visit or ongoing engagement.

### Activation Gap

- **2** of **3** users in the last-7-day signup cohort have 0 saved events.
- Cohort activation rate: **33.3%**; activation gap: **66.7%**.
- The API cannot distinguish “no interesting event found,” onboarding
  confusion, or an immediate bounce. Search history and onboarding completion
  are not exposed.
- One new user saved an event on signup day. This is a useful example of the
  desired first-session behavior, not a statistically meaningful conclusion.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records
  returned by the admin API are active; there is no complete unsubscribe-event
  history, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **N/A**; no `last_login_at`, `last_seen_at`,
  or equivalent visit signal exists.
- Alert-fatigue candidates: **N/A**; `/api/admin/alerts` returned 0 records,
  and delivery/open/click telemetry is unavailable. No watchlist rows have a
  target price.
- Drip sends recorded: **0**. The drip endpoint returned no send records and
  20 pending users in its preview.

### Actions Triggered

- Win-back emails queued: **0**. No approved lifecycle-email queue or scoped
  send endpoint exists.
- Re-engagement nudges sent: **0**.
- Send-ready intervention drafts: [growth-churn-interventions-2026-12-12.md](growth-churn-interventions-2026-12-12.md)
- Psychology recommendation: [psychology-optimization-2026-12-12.md](psychology-optimization-2026-12-12.md)

### Handoffs

- **CRO Agent:** [cro-growth-handoff-2026-12-12.md](cro-growth-handoff-2026-12-12.md) — 2-user activation gap in the current signup cohort.
- **Email Agent:** [growth-churn-interventions-2026-12-12.md](growth-churn-interventions-2026-12-12.md) — compliant drafts blocked pending consent, suppression, and delivery controls.

### Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or measured activity events so at-risk and
   churn segments can be computed.
2. Add an idempotent lifecycle-email queue with consent/suppression checks,
   audit logging, unsubscribe handling, and delivery outcomes.
3. Add open/click/unsubscribe attribution before judging retention copy.
4. Store daily metric snapshots so “vs Yesterday” is evidence-based.
