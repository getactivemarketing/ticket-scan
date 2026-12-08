## Growth Daily — 2026-12-08

Snapshot pulled from the live admin API on 2026-12-08. The requested `churn-prevention` and `marketing-psychology` skills are not installed, so the lifecycle and behavioral frameworks were applied manually. The product-status restriction is in force; this report makes no public claims about price tracking, price history, price movement, or price alerts.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 3 | 1.1% | +1 |
| Activated (has saved event) | 158 | 56.2% | 0 |
| Active (visited in 7 days) | n/a | n/a | Not tracked |
| At-risk (no visit 7–14d) | n/a | n/a | Not tracked |
| Churned (no visit 14d+) | n/a | n/a | Not tracked |

“Activated” means a user has at least one watchlist row; it does not prove a recent visit. The live API reports 281 users and 261 saved-event rows. Visit-based cohorts cannot be calculated because no last-login, last-seen, or page-visit field is exposed.

### Activation Gap

- **3** users signed up in the rolling last-seven-day cohort with 0 saved events (**100.0%** of the cohort).
- Internal CRO handoff records: `milesherron@gmail.com`, `geordiemann103082@gmail.com`, `darleneanne33@yahoo.com`.
- Top reason: **not determinable**. Search, onboarding-step, empty-result, bounce, and last-seen events are not exposed.
- There were **0 saved-event additions** in the rolling seven-day window returned by the admin watchlist endpoint.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint returned 8 active subscribers and no recent inactive record; this is not a complete unsubscribe audit.
- Users entering “at-risk” today: **n/a**. Visit recency is not stored.
- Alert-fatigue candidates: **n/a**. Delivery and click telemetry are not exposed; the alerts endpoint returned 0 records.
- Drip delivery: **0 recorded sends**. `/api/admin/drip-stats` returned an empty sent-statistics array.

### Churn Intervention

No win-back or re-engagement emails were queued or sent. The current API has no supported win-back queue, last-seen predicate, consent segmentation, suppression check, or delivery log. Compliant draft copy is in [growth-churn-interventions-2026-12-08.md](growth-churn-interventions-2026-12-08.md).

| Tier | Eligible cohort | Count today | Send timing |
|---|---|---:|---|
| Gentle nudge | 7–10 days inactive | n/a | Hold until visit tracking and consent checks exist |
| Value reminder | 10–14 days inactive | n/a | Hold until inactivity and engagement are verifiable |
| Win-back | 14+ days inactive | n/a | Hold until inactivity, consent, suppression, and delivery logging exist |

### Actions Triggered

- Win-back emails queued: **0**
- Re-engagement nudges sent: **0**
- Activation-gap handoff: [cro-handoff-2026-12-08.md](cro-handoff-2026-12-08.md)
- Email-agent handoff: [email-handoff-2026-12-08.md](email-handoff-2026-12-08.md)
- Psychology recommendation: [psychology-optimization-2026-12-08.md](psychology-optimization-2026-12-08.md)

### Data Sources / Limitations

- `/api/admin/stats`: 281 users, 3 users this week, 261 watchlist items, 0 active alerts, 0 triggered alerts, 8 active subscribers.
- `/api/admin/users?limit=10000`: 281 users with signup time and per-user saved-event counts.
- `/api/admin/watchlist?limit=10000`: 261 saved-event rows; 158 unique users represented.
- `/api/admin/newsletter?limit=10000`: 8 active subscribers; no recent inactive record observed.
- `/api/admin/alerts?limit=10000`: 0 records.
- `/api/admin/drip-stats`: empty sent-statistics response.
- No admin endpoint currently exposes login recency, page visits, email opens/clicks, or unsubscribe event history.
