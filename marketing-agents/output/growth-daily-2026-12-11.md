## Growth Daily — 2026-12-11

Snapshot pulled from the production admin API on 2026-12-11. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this environment; equivalent retention and behavior-design guidance was applied manually. Product-status restrictions are in force: this report does not claim price tracking, price history, alerts, price movement, or buy/wait guidance.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 3 | 1.1% | 0; unchanged |
| Activated (has saved event) | 159 | 56.4% | 0; unchanged |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Total registered users: **282**. Total saved-event rows: **262**. “Activated” means the user has at least one watchlist row; it does not prove a recent visit or ongoing engagement. The comparison uses the 2026-12-10 dashboard, which reported the same totals.

### Activation Gap

- **2 of 3** users in the last-7-day signup window have 0 saved events.
- Cohort activation rate: **33.3%**; activation gap: **66.7%**.
- The API cannot distinguish “no interesting event found,” onboarding confusion, or an immediate bounce. Search history, onboarding completion, and page-level conversion are not exposed.
- The one activated signup saved **RUSH: Fifty Something** at Rogers Place on signup day. Useful directional evidence, not a sample large enough to generalize.

### Churn Signals

- Unsubscribes since 2026-12-10 00:00 UTC: **0 observed**. All 8 newsletter records are active; the API does not expose a complete unsubscribe-event stream, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **N/A**; no `last_login_at`, `last_seen_at`, or equivalent visit signal exists.
- Alert-fatigue candidates: **N/A**; `/api/admin/alerts` returned no rows, and delivery/open/click telemetry is unavailable. This is not evidence that users received no messages.
- Drip sends recorded: **0**; the endpoint returned an empty send log and 20 pending users in its preview.

### Actions Triggered

- Win-back emails queued: **0**. No approved lifecycle-email queue or scoped send endpoint exists, and the audience cannot be segmented by inactivity.
- Re-engagement nudges sent: **0**.
- Send-ready intervention drafts: [email/churn-interventions-2026-12-11.md](email/churn-interventions-2026-12-11.md)
- Psychology recommendation: [psychology-optimization-2026-12-11.md](psychology-optimization-2026-12-11.md)

### Handoffs

- **CRO Agent:** [cro-handoff-2026-12-11.md](cro-handoff-2026-12-11.md) — 2-user activation gap in the current signup cohort; instrument and improve the path to a first saved event.
- **Email Agent:** [email/churn-interventions-2026-12-11.md](email/churn-interventions-2026-12-11.md) — compliant drafts, blocked pending visit signals, consent/suppression checks, and delivery telemetry.

### Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or measured activity events so at-risk and churn segments can be computed.
2. Add an idempotent lifecycle-email queue with consent/suppression checks, audit logging, and delivery outcomes.
3. Add open/click/unsubscribe attribution before judging retention copy.
4. Store daily metric snapshots so “vs Yesterday” remains evidence-based.
