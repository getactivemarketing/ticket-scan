## Growth Daily — 2026-12-10

Snapshot pulled from the production admin API on 2026-12-10. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this environment; equivalent frameworks were applied manually. Product-status restrictions are in force: this report does not claim price tracking, price history, alerts, price movement, or buy/wait guidance.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (API’s last-7-day window) | 3 | 1.1% | Baseline unavailable |
| Activated (has saved event) | 159 | 56.4% | Baseline unavailable |
| Active (visited in 7 days) | N/A | N/A | Not instrumented |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented |

Total registered users: **282**. Total saved-event rows: **262**. “Activated” means the user has at least one watchlist row; it does not prove a recent visit or ongoing engagement. The API reports **0** watchlist rows with a target price and **0** triggered alerts; those are not used as retention claims because price tracking is currently down.

### Activation Gap

- **2** of the **3** users in the API’s last-7-day signup window have 0 saved events.
- Cohort activation rate: **33.3%**; activation gap: **66.7%**.
- The current API cannot distinguish “no interesting event found,” onboarding confusion, or an immediate bounce. Search history, onboarding completion, and page-level conversion are not exposed.
- The newest activated user saved **RUSH: Fifty Something** at Rogers Place on the signup day. This confirms the desired first-session behavior, but it is not a representative sample.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records returned are active; the API does not expose a complete unsubscribe-event history, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **N/A**; no `last_login_at`, `last_seen_at`, or equivalent visit signal exists.
- Alert-fatigue candidates: **N/A**; `/api/admin/alerts` returned an empty dataset, and delivery/open/click telemetry is unavailable.
- Drip sends recorded: **0**. The drip endpoint returned no send records and 20 pending users in its preview.

### Actions Triggered

- Win-back emails queued: **0**. No approved lifecycle-email queue or scoped send endpoint exists.
- Re-engagement nudges sent: **0**.
- Send-ready intervention drafts: [email/churn-interventions-2026-12-10.md](email/churn-interventions-2026-12-10.md)
- Psychology recommendation: [psychology-optimization-2026-12-10.md](psychology-optimization-2026-12-10.md)

### Handoffs

- **CRO Agent:** [cro-handoff-2026-12-10.md](cro-handoff-2026-12-10.md) — 2-user activation gap in the current signup cohort; instrument and improve the path to a first saved event.
- **Email Agent:** [email/churn-interventions-2026-12-10.md](email/churn-interventions-2026-12-10.md) — compliant drafts, blocked pending visit signals, suppression checks, consent, and delivery telemetry.

### Engineering Follow-ups

1. Add privacy-safe `last_seen_at` or measured activity events so at-risk and churn segments can be computed.
2. Add an idempotent lifecycle-email queue with consent/suppression checks, audit logging, and delivery outcomes.
3. Add open/click/unsubscribe attribution before judging retention copy.
4. Store daily metric snapshots so “vs Yesterday” is evidence-based.
