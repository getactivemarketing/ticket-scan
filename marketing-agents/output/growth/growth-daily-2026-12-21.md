# Growth Daily — 2026-12-21

Production snapshot pulled from the deployed admin API on 2026-12-21. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; equivalent retention and behavior-design guidance was applied manually. Product-status restrictions are in force: this report makes no claims about price tracking, price history, price movement, price alerts, or buy/wait guidance.

## User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 2 | 0.7% | N/A — no verified snapshot |
| Activated (has saved event) | 161 | 56.7% | N/A — no verified snapshot |
| Active (visited in 7 days) | unavailable | — | Visit data not exposed |
| At-risk (no visit 7–14d) | unavailable | — | Visit data not exposed |
| Churned (no visit 14d+) | unavailable | — | Visit data not exposed |

Total registered users: **284**. Total saved-event rows: **265**. “Activated” means a user has at least one saved event; it does not prove a recent visit or ongoing engagement. The activity endpoint exposes only a capped recent feed of signup, saved-event, and newsletter events, not login or page-visit telemetry.

## Activation Gap

- **0 of 2** users signed up in the last seven days with zero saved events.
- Cohort activation rate: **100.0%**; activation gap: **0.0%**.
- **123 of 284 users (43.3%)** have no saved event overall. This is the larger onboarding opportunity, but it is not a churn measure.
- Top reason is not determinable: search history, onboarding completion, result quality, and bounce data are not exposed.
- CRO handoff: [activation-gap-handoff-2026-12-21.md](../cro/activation-gap-handoff-2026-12-21.md)

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records returned are active; there is no complete unsubscribe-event audit, so this is not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **unavailable**; no `last_login_at`, `last_seen_at`, or equivalent visit signal exists.
- Alert-fatigue candidates: **unavailable**. The API reports 0 alerts, but product status says price tracking and alerts are down; zero is a system-state count, not engagement evidence.
- Drip sends recorded: **0**; `/api/admin/drip-stats` returned no sent rows and 20 pending users in its capped preview. The drip was not triggered because its campaign copy references unavailable functionality.

## Actions Triggered

- Win-back emails queued: **0**.
- Re-engagement nudges sent: **0**.
- Reason: no approved lifecycle-email queue/send endpoint, no verified inactive-user segment, and no delivery/suppression audit. Send-ready drafts are in [growth-churn-interventions-2026-12-21.md](growth-churn-interventions-2026-12-21.md) and the Email Agent handoff is [email-agent-winback-2026-12-21.md](../email/email-agent-winback-2026-12-21.md).

## Psychology-Driven Optimization

**Principle:** Endowment effect, reinforced by commitment and consistency.

**Where:** Empty watchlist state and post-save confirmation.

**Exact copy/UX change:**

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, and official buying links handy.

Primary CTA: **Find an event**.

After save:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Review the event details, venue guide, onsale timing, and official places to buy whenever you’re ready. You can remove it anytime.

Expected impact: hypothesis is higher signup-to-first-save completion and more return visits because the saved item feels concrete and reversible. Measure signup → first save, first save → watchlist review, and outbound ticket click once those events are instrumented. Detail: [psychology-optimization-2026-12-21.md](psychology-optimization-2026-12-21.md)

## Measurement Blockers

- Add privacy-safe `last_seen_at` or equivalent visit telemetry.
- Add email delivery, open, click, bounce, complaint, and unsubscribe attribution.
- Add an idempotent lifecycle-email queue with consent, suppression, frequency caps, and audit logging.
- Store daily metric snapshots so “vs yesterday” is evidence-based.
- Rewrite or pause drip messages that refer to unavailable price functionality before sending pending campaigns.
