# Growth Daily — 2026-12-26

Data pulled from the deployed admin API on 2026-12-26. Counts below are observed rows, not modeled estimates. The requested `churn-prevention` and `marketing-psychology` skills are not installed in this workspace; the intervention and recommendation use the task brief's tier/principle framework.

## User Health

| Segment | Count | % of Total | vs Yesterday |
|---|---:|---:|---|
| New (last 7 days) | 0 | 0.0% | Not available from yesterday's report |
| Activated (has watchlist) | 161 | 56.7% | Not available from yesterday's report |
| Active (visited in 7 days) | N/A | N/A | No login/visit field or event is exposed |
| At-risk (no visit 7–14d) | N/A | N/A | No login/visit field or event is exposed |
| Churned (no visit 14d+) | N/A | N/A | No login/visit field or event is exposed |

Platform totals: 284 users, 265 watchlist items, 36 favorites, and 8 active newsletter subscribers. The latest signup is 2026-12-18, so there were no signups in the seven-day window ending today.

## Activation Gap

- **0** users signed up in the last 7 days with zero watchlist items.
- This is a zero-sized cohort, not proof that onboarding is healthy: the API shows no new users in the window.
- Historical snapshot: 161 of 284 users (56.7%) have at least one watchlist item.
- Top reasons: not determinable. No funnel, session, search, or onboarding-completion events are exposed.

**CRO handoff:** preserve the 56.7% activated baseline, but add signup → first search → first watchlist-add instrumentation before judging onboarding changes. Do not use “price alert” as the activation milestone while price tracking is down; use “saved an event to your watchlist.”

## Churn Signals

- Unsubscribes in the last 24 hours: **0 observed**. The newsletter endpoint returned 8 active subscribers and no inactive rows; it does not provide a separate unsubscribe event stream.
- Users entering at-risk today: **N/A** — no last-login or visit timestamp.
- Alert-fatigue candidates: **N/A** — alert delivery and click telemetry are unavailable. The alerts endpoint returned an empty list and stats report 0 triggered alerts, consistent with the known price-tracking outage, not proof of engagement.
- Drip sends: **0 recorded**. `/api/admin/drip-stats` returned `stats: []`; 20 pending users were returned, all with `last_email_sent: 0`.

## Churn Intervention

No emails were sent or queued. There is no dedicated win-back endpoint, the drip path has zero recorded sends, and manually triggering the drip runner could send a backlog to real inboxes. Price-movement language was intentionally excluded because price tracking is down.

### Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Still deciding on {{event_name}}?

**Timing:** Queue for the user's next local-time weekday evening once visit data and a tested send path exist.

**Body:**

> You saved **{{event_name}}** at **{{venue}}** to your TicketScan watchlist. The useful next step is still there: check the event page for onsale details, venue sections, and links to the official ticket sellers.
>
> Ticket-buying sanity check: compare the all-in total, confirm the date and venue, and be suspicious of listings that are “too good to be true.”
>
> **Open your watchlist →** {{watchlist_url}}

### Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

**Timing:** Queue for the user's next local-time weekday evening; cap at one send per seven days.

**Body:**

> You have **{{watchlist_count}}** saved event{{plural}} in TicketScan. We can help you revisit the practical details: onsale and presale timing, venue seating sections, capacity, and where to buy.
>
> Pick the event you care about most and check its page before tickets get complicated.
>
> **Review your saved events →** {{watchlist_url}}

### Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved your seat in the audience (figuratively)

**Timing:** One send at the user's local-time weekday evening, followed by suppression for 30 days.

**Body:**

> You saved **{{watchlist_count}}** event{{plural}} and then disappeared into the ticketing wilderness. Fair enough — life is busy, fees are weird, and “section 214” is not a personality.
>
> Come back when you're ready: TicketScan can surface event details, onsale timing, venue guides, and links to buy from the relevant ticket sellers.
>
> **See your watchlist →** {{watchlist_url}}

These are content-ready templates for the Email Agent, not evidence that any recipient is currently eligible. Personalization fields must be filled from live watchlist rows only. Do not add price-drop, price-history, buy/wait, target-price, or “we'll tell you when it drops” language.

## Psychology-Driven Micro-Optimization

**Principle:** Endowment effect / commitment and consistency.

**Where:** Watchlist empty state and post-save confirmation.

**Exact UX copy:**

> **Your watchlist is ready for its first event.** Save an event to keep its onsale details, venue guide, and buy links in one place.

After the first save:

> **Nice — {{event_name}} is on your list.** Add another event or open the venue guide to compare the practical details.

**Expected impact:** Low-risk improvement to first-value clarity and second-watchlist action. It gives the user a concrete ownership cue without implying that TicketScan is tracking prices or sending alerts. Instrument `watchlist_empty_view`, `watchlist_added`, and `watchlist_second_add`; validate against the current 56.7% historical activation baseline.

## Actions Triggered

- Win-back emails queued: **0** — no supported send path and no measurable visit-based eligibility.
- Re-engagement nudges sent: **0** — same constraint.
- CRO handoff: activation-gap result and instrumentation recommendation above.
- Email handoff: three compliant templates above; do not trigger bulk delivery until the drip path is diagnosed and a test send is approved.

## Sources and Caveats

- `/api/admin/stats`: 284 users, 265 watchlist items, 36 favorites, 8 active subscribers, 0 active alerts, 0 triggered alerts.
- `/api/admin/users?limit=1000`: 284 users; 161 with at least one watchlist item; 0 signups in the last seven days.
- `/api/admin/drip-stats`: no sent statistics; 20 pending users, all with `last_email_sent: 0`.
- `/api/admin/alerts?limit=1000`: empty result; alert engagement is not exposed.
- `/api/admin/newsletter?limit=1000`: 8 active subscribers; no inactive rows returned.
- `/api/admin/activity?limit=1000`: signup, watchlist, and active-newsletter events only; no login, visit, open, click, or unsubscribe event stream.
