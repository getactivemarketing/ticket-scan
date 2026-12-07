## Growth Daily — 2026-12-07

Snapshot pulled from the live admin API on 2026-12-07. The requested `churn-prevention` and `marketing-psychology` skills are not installed, so the tier framework and psychology recommendation were applied manually.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 2 | 0.7% | n/a |
| Activated (has watchlist) | 158 | 56.4% | n/a |
| Active (visited in 7 days) | n/a | n/a | Not tracked |
| At-risk (no visit 7–14d) | n/a | n/a | Not tracked |
| Churned (no visit 14d+) | n/a | n/a | Not tracked |

“Activated” means a user has at least one watchlist row; it does not prove a recent visit. The API reports 280 users and 261 watchlist rows. Visit-based cohorts cannot be calculated because there is no last-login, last-seen, or page-visit field.

### Activation Gap

- **2** users signed up in the last 7 days with 0 watchlist items (**100.0%** of the new-user cohort).
- Gap users for the CRO handoff: `geordiemann103082@gmail.com`, `darleneanne33@yahoo.com`.
- Top reason: not determinable. Search, onboarding-step, bounce, and last-seen events are not exposed.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint returned 8 active subscribers and no recent inactive rows; this is not a complete unsubscribe audit.
- Users entering “at-risk” today: **n/a**. No login or last-visit field exists.
- Alert-fatigue candidates: **0 observable**. The alerts endpoint returned HTTP 200 with 0 alerts, and stats report 0 active and 0 triggered alerts. This is not evidence of engagement or click-through.
- Drip delivery: **0 recorded sends**. `/api/admin/drip-stats` returned an empty sent-statistics array; its pending list is capped at 20 users.

### Actions Triggered

- Win-back emails queued: **0**. There is no supported win-back queue endpoint, and no safe inactivity predicate.
- Re-engagement nudges sent: **0**. No send was authorized by this monitoring task.
- Activation-gap handoff: **2 users**; see `cro-handoff-2026-12-07.md`.
- Win-back copy handoff: see `growth-churn-interventions-2026-12-07.md` and `email-handoff-2026-12-07.md`.

### Psychology-Driven Micro-Optimization

Principle: **Commitment and consistency**, applied to the post-signup empty-watchlist state.

Exact copy:

> Your ticket shortlist is one event away. Save a game, concert, or show to keep its date, venue, onsale details, and buying links in one place.

Primary CTA: **Find an event to save**

Progress cue: `Account created ✓ → Save an event → Check the details`

Expected impact: make the next action concrete and address the 100% empty-watchlist rate in this week’s two-user signup cohort. Validate with `signup_complete` and `watchlist_add`; use the next 30 signups as the initial test cohort.

### Data Sources / Limitations

- `/api/admin/stats`: 280 users, 2 users this week, 261 watchlist items, 0 active alerts, 0 triggered alerts, 8 active subscribers.
- `/api/admin/users?limit=10000`: 280 users with signup time and watchlist counts.
- `/api/admin/watchlist?limit=10000`: 261 watchlist rows; 158 unique users represented.
- `/api/admin/newsletter?limit=10000`: 8 active subscribers; no recent unsubscribe row observed.
- `/api/admin/alerts?limit=10000`: HTTP 200, 0 alerts.
- `/api/admin/drip-stats`: 0 sent-stat rows; pending users are endpoint-capped at 20.

