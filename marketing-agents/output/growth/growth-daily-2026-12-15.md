## Growth Daily — 2026-12-15

Production snapshot pulled from the deployed admin API on 2026-12-15. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; equivalent retention and behavioral frameworks were applied manually. Product-status restrictions are in force.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---:|
| New (last 7 days) | 1 | 0.4% | unavailable — no 2026-12-14 snapshot |
| Activated (has saved event) | 159 | 56.4% | unavailable — no 2026-12-14 snapshot |
| Active (visited in 7 days) | unavailable | — | Visit data not exposed |
| At-risk (no visit 7–14d) | unavailable | — | Visit data not exposed |
| Churned (no visit 14d+) | unavailable | — | Visit data not exposed |

“Activated” means at least one watchlist row exists. It does not prove a recent visit or engagement. The remaining 123 users (43.6%) have no saved event. There are 262 watchlist rows in total.

### Activation Gap

- **0** users signed up in the last 7 days with 0 saved events.
- **1 of 1** new users signed up in the last 7 days and has saved an event.
- Top reasons for non-activation: **not determinable**. Search history, onboarding completion, event-result quality, and bounce data are not exposed by the admin API.
- CRO handoff: [activation-gap-2026-12-15.md](../cro-requests/activation-gap-2026-12-15.md)

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records returned by the admin API are active; there is no unsubscribe-event audit, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **unavailable**; no `last_login_at`, `last_seen_at`, or visit event exists.
- Alert-fatigue candidates: **0 measurable**. The admin API returned 0 triggered alerts and 0 watchlist rows with a target price. Because price tracking is down, these are system-state counts, not engagement evidence.
- The admin alert endpoint returned an empty set. No price-based intervention was created.

### Actions Triggered

- Win-back emails queued: **0**.
- Re-engagement nudges sent: **0**.
- Reason: there is no lifecycle-email queue/send endpoint, no verified inactive-user segment, and no delivery/suppression audit. The existing drip endpoint has no sent-statistics rows; it was not triggered because its campaign copy references unavailable product functionality.
- Compliant intervention drafts: [churn-interventions-2026-12-15.md](churn-interventions-2026-12-15.md)
- Email-agent handoff: [email-agent-winback-2026-12-15.md](../email/email-agent-winback-2026-12-15.md)

### Psychology-Driven Micro-Optimization

**Principle:** Endowment effect, with a small commitment cue.

**Where:** The first-save confirmation and the returning-user dashboard.

**Exact copy/UX change:**

> Saved to **your ticket list**: {{event_name}} on {{event_date}} at {{venue}}. Review onsale timing, venue tips, and purchase links whenever you’re ready.

Primary CTA: **Review your saved event**. Secondary CTA: **Find another event**. Add the small reassurance: “You can remove it anytime.”

**Expected impact:** Hypothesis: improve first-save completion and repeat list visits by making the saved item feel useful and reversible. Measure signup → first save, first save → list review, and seven-day return once those events are instrumented.

Detail: [psychology-optimization-2026-12-15.md](psychology-optimization-2026-12-15.md)

### Measurement Blockers

- `/api/admin/activity` exposes signup, saved-event, and newsletter events only; it has no visit, login, search, compare, email-open, or email-click events.
- `/api/admin/drip-stats` returned no sent-statistics rows and 20 pending users.
- Add `last_seen_at`, email delivery/open/click/bounce/complaint/unsubscribe attribution, daily metric snapshots, and an idempotent lifecycle-email queue with suppression and audit logging.
