## Growth Daily — 2026-12-31

Snapshot pulled from the deployed admin API at 2026-12-31 12:00 UTC. The available API exposes signup and watchlist creation data, but not login/session timestamps, email opens/clicks, or a complete unsubscribe event stream.

### User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 1 | 0.4% | N/A — prior snapshot unavailable |
| Activated (has watchlist) | 161 | 56.5% | N/A |
| Active (visited in 7 days) | N/A | N/A | Not instrumented in admin API |
| At-risk (no visit 7–14d) | N/A | N/A | Not instrumented in admin API |
| Churned (no visit 14d+) | N/A | N/A | Not instrumented in admin API |

Additional platform totals: 285 registered users, 265 watchlist rows, 36 favorites, 8 active newsletter subscribers, and 0 active target-price rows. The target-price count is an internal diagnostic only; price tracking and price alerts are currently unavailable and are not used in copy below.

### Activation Gap

- **1** user registered in the last 7 days and has **0** watchlist items (100% of the new-user cohort).
- There were **0 watchlist additions in the last 24 hours**. The latest recorded add was 2026-12-21 08:04 UTC.
- Reason is not determinable from the current telemetry. The most useful hypotheses to test are: no relevant event found, unclear value of saving an event, or signup completed without a next-step prompt.

### Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The API currently returns subscriber state, not a reliable unsubscribe-event history.
- Users entering at-risk today: **N/A** — no last-visit field or session table is exposed.
- Alert-fatigue candidates: **N/A / not applicable**. There are 0 triggered alert records, and price tracking is down.
- Drip status: **0 sends recorded**; the API returns 20 pending users, including users 12–79 days past signup. This is an operational gap, not evidence that those users are inactive.

### Actions Triggered

- Win-back emails sent: **0**. No safe sending endpoint exists for this intervention, and inactivity cannot be verified.
- Review-ready re-engagement email set: **3 tier templates** prepared in [email-agent-winback-2026-12-31.md](../email/email-agent-winback-2026-12-31.md).
- Activation handoff prepared for CRO in [growth-activation-handoff-2026-12-31.md](../cro/growth-activation-handoff-2026-12-31.md).

### Churn Intervention Decision

Because visit and click telemetry is missing, do not auto-send Tier 1–3 messages based on age alone. If engineering supplies a verified `last_seen_at` and email engagement fields, use the templates with this timing:

- Tier 1, 7–10 days inactive: send at 10:00 local time; remind the user that their saved shortlist is still available and point to event discovery.
- Tier 2, 10–14 days inactive: send at 10:00 local time; offer a practical “check your shortlist” nudge and venue/onsale guidance.
- Tier 3, 14+ days inactive: send at 11:00 local time; use a low-pressure restart message with a link to search upcoming events.

All copy deliberately omits price tracking, price history, alerts, price movement, buy/wait recommendations, and price-derived statistics because those product claims are currently false.

### Psychology-Driven Optimization

**Principle:** Endowment effect / ownership framing.

**Where:** The post-signup empty-watchlist state and the first-run dashboard.

**Exact copy/UX change:**

> Your watchlist is your ticket shortlist. Save an event now so it’s one click away when you’re ready to check dates, venues, and where to buy.

Button: **Find an event to save**

Show three concrete entry points below the button: **Search events**, **Browse venue guides**, and **See upcoming onsales**.

**Expected impact:** This targets the measured activation gap directly: 1 of 1 new users in the current seven-day cohort has saved nothing. The recommendation is a testable hypothesis, not a measured lift; evaluate signup → first watchlist save within 24 hours against the current baseline.

### Data Quality / Instrumentation Requests

1. Add `last_seen_at` or a session event stream to support active, at-risk, and churned cohorts.
2. Add email delivery, open, click, bounce, complaint, and unsubscribe events keyed to user/campaign.
3. Add a real activation event for `watchlist_add` and a reason code for empty-search exits.
4. Repair or explicitly disable the drip scheduler before any retention claim is made; today’s endpoint reports no sends and 20 pending users.
