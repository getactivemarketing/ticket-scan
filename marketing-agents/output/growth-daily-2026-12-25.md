## Growth Daily — 2026-12-25

Production snapshot pulled from the deployed admin API on 2026-12-25. The
requested `churn-prevention` and `marketing-psychology` skills are not
installed in this workspace; equivalent retention and behavior-design
guidance was applied manually. Product-status restrictions are in force: this
report makes no public claims about price tracking, price history, price
movement, price alerts, or buy/wait guidance.

### User Health

| Segment | Count | % of total | vs yesterday |
|---|---:|---:|---|
| New (last 7 days) | 2 | 0.7% | 0 |
| Activated (has saved event) | 161 | 56.7% | 0 |
| Active (visited in 7 days) | unavailable | — | Visit data not exposed |
| At-risk (no visit 7–14d) | unavailable | — | Visit data not exposed |
| Churned (no visit 14d+) | unavailable | — | Visit data not exposed |

Total registered users: **284**. Total saved-event rows: **265**. “Activated”
means a user has at least one saved event; it does not prove a recent visit or
ongoing engagement. The activity endpoint exposes only a capped feed of
signup, saved-event, and newsletter events, not login or page-visit telemetry.

### Activation Gap

- **0 of 2** users signed up in the last seven days with zero saved events.
- Cohort activation rate: **100.0%**; activation gap: **0.0%**.
- **123 of 284 users (43.3%)** have no saved event overall. This is the larger
  onboarding opportunity, but it is not a churn measure.
- Recent activity feed shows **0** events on 2026-12-24, and 5 events in the
  seven-day window: 2 signups and 3 saved-event actions.
- Top reason for non-activation is not determinable: search history, onboarding
  completion, result quality, and bounce data are not exposed.
- CRO handoff: [activation-gap-handoff-2026-12-25.md](cro/activation-gap-handoff-2026-12-25.md)

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. All 8 newsletter records
  returned are active; there is no complete unsubscribe-event audit, so this is
  not proof that no unsubscribe occurred.
- Users entering “at-risk” today: **unavailable**; no `last_login_at`,
  `last_seen_at`, or equivalent visit signal exists.
- Alert-fatigue candidates: **unavailable / not applicable**. The API returned
  0 alert records, and product status says the price-tracking and alert system
  is down; zero is a system-state count, not engagement evidence.
- Drip sends recorded: **0**; `/api/admin/drip-stats` returned no sent rows and
  a capped preview of 20 pending users. The preview contains 1 user at 7–10
  days and 18 users beyond 14 days, but signup age is not a substitute for
  verified inactivity.

### Actions Triggered

- Win-back emails queued: **0**.
- Re-engagement nudges sent: **0**.
- Reason: no approved lifecycle-email queue/send endpoint, no verified
  inactive-user segment, and no delivery/suppression audit. The legacy drip
  runner was not triggered because its pending campaign is not approved for
  current product claims.
- Send-ready drafts: [growth-churn-interventions-2026-12-25.md](growth-churn-interventions-2026-12-25.md)
- Email handoff: [email-agent-winback-2026-12-25.md](email/email-agent-winback-2026-12-25.md)

### Psychology-Driven Optimization

**Principle:** Reciprocity, paired with the endowment effect.

**Where:** The first-save confirmation and the empty watchlist state.

**Exact copy/UX change:**

Empty state:

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, venue guide, and official buying links handy.

Primary CTA: **Find an event**

After save:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Your event page keeps the details, venue guide, onsale timing, and official places to buy together. You can remove it anytime.

Expected impact: a testable hypothesis of higher signup-to-first-save
completion and more watchlist revisits because the user receives immediate,
concrete utility and feels ownership of the saved item. No lift is claimed
without instrumentation.

### Measurement Blockers

- Add privacy-safe `last_seen_at` or equivalent visit telemetry.
- Add email delivery, open, click, bounce, complaint, and unsubscribe
  attribution.
- Add an idempotent lifecycle-email queue with consent, suppression, frequency
  caps, and audit logging.
- Store daily metric snapshots so “vs yesterday” remains evidence-based.
- Rewrite or pause drip messages that refer to unavailable functionality before
  sending pending campaigns.
