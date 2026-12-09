## Growth Daily — 2026-12-09

Snapshot pulled from the deployed admin API on 2026-12-09. The requested
`churn-prevention` and `marketing-psychology` skills are not installed, so the
lifecycle and behavioral recommendations were applied manually. Product-status
restrictions are in force: this report does not make claims about price
tracking, price history, price movements, or price alerts.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 3 | 1.1% | 0 |
| Activated (has saved event) | 158 | 56.2% | 0 |
| Active (visited in 7 days) | n/a | n/a | Not tracked |
| At-risk (no visit 7–14d) | n/a | n/a | Not tracked |
| Churned (no visit 14d+) | n/a | n/a | Not tracked |

“Activated” means a user has at least one saved-event row. It does not prove a
recent visit. The API exposes account creation and saved-event counts, but no
last-login, last-seen, session, or page-visit field. The 3 new users are all
currently unactivated; individual addresses are intentionally omitted from
this cross-agent handoff.

### Activation Gap

- **3** users signed up in the rolling seven-day cohort with 0 saved events
  (**100.0%** of that cohort).
- Cause is **not determinable**: search starts, empty results, onboarding
  steps, bounce, and last-seen events are not exposed.
- The live users endpoint reports **0 saved-event rows for the rolling
  seven-day signup cohort**. This is an account-to-save comparison, not a
  visit or funnel measurement.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint
  returned 8 active subscribers and no recent inactive record; this is not a
  complete unsubscribe audit.
- Users entering “at-risk” today: **n/a**. Visit recency is not stored.
- Alert-fatigue candidates: **n/a**. Alert delivery and click telemetry are
  not exposed; the alerts endpoint returned 0 records.
- Drip delivery: **0 recorded sends**. `/api/admin/drip-stats` returned an
  empty sent-statistics array.

### Churn Intervention

No win-back or re-engagement emails were queued or sent. The current API has
no supported win-back queue, consent segmentation, suppression check, or
delivery log. Status-safe draft copy is in
[growth-churn-interventions-2026-12-09.md](growth-churn-interventions-2026-12-09.md).

| Tier | Eligible cohort | Count today | Send timing |
|---|---|---:|---|
| Gentle nudge | 7–10 days inactive | n/a | Hold until visit tracking and consent checks exist |
| Value reminder | 10–14 days inactive | n/a | Hold until inactivity and engagement are verifiable |
| Win-back | 14+ days inactive | n/a | Hold until consent, suppression, and delivery logging exist |

### Actions Triggered

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- Activation-gap handoff: [cro-handoff-2026-12-09.md](cro-handoff-2026-12-09.md)
- Email-agent handoff: [email-handoff-2026-12-09.md](email-handoff-2026-12-09.md)
- Psychology recommendation: [psychology-optimization-2026-12-09.md](psychology-optimization-2026-12-09.md)

### Data Sources / Limitations

- `/api/admin/stats`: 281 users, 3 users this week, 261 saved-event rows,
  0 active alerts, 0 triggered alerts, 8 active subscribers, 36 favorites.
- `/api/admin/users?limit=10000`: 281 users with signup time and per-user
  saved-event counts.
- `/api/admin/activity`: recent signups, saved-event additions, and newsletter
  additions only; it is not a visit log.
- `/api/admin/newsletter?limit=10000`: 8 active subscribers; no recent
  inactive record observed.
- `/api/admin/alerts?limit=10000`: 0 records.
- `/api/admin/drip-stats`: empty sent-statistics response; pending queue is
  capped at 20 users.
