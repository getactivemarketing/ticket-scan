# Growth Daily — 2026-12-17

Production snapshot pulled from the deployed admin API on 2026-12-17. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; equivalent retention and behavioral frameworks were applied manually. Product-status restrictions are in force: this report makes no claims about price tracking, price history, price movement, or working price alerts.

## User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 0 | 0.0% | -1 from 2026-12-16 |
| Activated (has watchlist) | 159 | 56.4% | 0 |
| Active (visited in 7 days) | unavailable | — | Visit data not exposed |
| At-risk (no visit 7–14d) | unavailable | — | Visit data not exposed |
| Churned (no visit 14d+) | unavailable | — | Visit data not exposed |

Total registered users: **282**. The API reports **262** saved-event rows; **159** users have at least one and **123** have none. “Activated” means a saved-event row exists, not that the user recently visited.

## Activation Gap

- **0** users signed up in the API’s last-seven-day window.
- **0** users in that cohort had zero saved events; activation gap is **0 (0.0%)**.
- The full-base opportunity remains **123 users (43.6%)** with no saved event.
- Top reason is not determinable: search history, onboarding completion, result quality, and bounce data are not exposed.
- CRO handoff: [activation-gap-2026-12-17.md](../cro-requests/activation-gap-2026-12-17.md)

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The endpoint returned 8 active subscribers and no unsubscribe-event audit exists, so this is not proof that unsubscribe events are fully instrumented.
- Users entering “at-risk” today: **unavailable**; no `last_login_at`, `last_seen_at`, or visit event exists.
- Alert-fatigue candidates: **unavailable**. `/api/admin/alerts` returned an empty set, but price tracking and alerts are currently down; zero is a system-state count, not engagement evidence.
- Active target-price rows: **0**.

## Actions Triggered

- Win-back emails queued: **0**.
- Re-engagement nudges sent: **0**.
- Reason: no targeted lifecycle-email queue/send endpoint, no verified inactive-user segment, and no delivery/suppression audit. The existing drip also has **0 recorded sends** and **20 pending users**; it was not triggered because its campaign copy references unavailable product functionality.
- Intervention drafts: [churn-interventions-2026-12-17.md](churn-interventions-2026-12-17.md)
- Email-agent handoff: [email-agent-winback-2026-12-17.md](../email/email-agent-winback-2026-12-17.md)

## Psychology-Driven Optimization

**Principle:** Endowment effect, reinforced by commitment and consistency.

**Where:** The empty watchlist state and the post-save confirmation.

**Exact copy/UX change:**

> Your watchlist is empty — save an event to keep the useful details handy. We’ll show the date, venue, onsale timing, and official places to buy.

Primary CTA: **Find an event**.

After save:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Review the event details, venue guide, and buying links whenever you’re ready. You can remove it anytime.

Expected impact: hypothesis is higher signup-to-first-save completion and more return visits because the saved item feels concrete and reversible. Measure `onboarding_view`, `event_search`, `watchlist_add`, `watchlist_view`, and `outbound_ticket_click` before estimating lift.

Detail: [psychology-optimization-2026-12-17.md](psychology-optimization-2026-12-17.md)

## Measurement Blockers

- Add privacy-safe `last_seen_at` or equivalent visit telemetry.
- Add email delivery, open, click, bounce, complaint, and unsubscribe attribution.
- Add daily metric snapshots so “vs yesterday” is evidence-based rather than dependent on a prior report.
- Add an idempotent lifecycle-email queue with consent, suppression, frequency caps, and audit logging.
- Fix or verify drip copy before sending any pending campaign messages.
