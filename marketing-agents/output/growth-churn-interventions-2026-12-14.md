# Churn intervention drafts — 2026-12-14

These are drafts only. No messages were queued or sent: production does not
expose reliable inactivity segments, consent/suppression state, or a scoped
lifecycle-email queue. The copy avoids disabled claims about price tracking,
price history, price movement, and price alerts.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Audience:** users confirmed inactive for 7–10 days after activity
instrumentation exists.

**Subject:** Your saved event is still on your radar

**Body:**

Hi {{first_name}},

You saved **{{event_name}}** at **{{venue}}** in {{city}}. Here’s a quick
reminder of the date: **{{event_date}}**.

TicketScan can help you revisit the event details, confirm the venue, and see
where tickets are available. If the event is no longer relevant, you can remove
it from your saved events.

— TicketScan

**Timing:** 10:00 a.m. recipient local time, once inactivity is measurable.

## Tier 2 — Value reminder (10–14 days inactive)

**Audience:** users confirmed inactive for 10–14 days with one or more saved
events.

**Subject:** A quick check-in on your saved events

**Body:**

Hi {{first_name}},

Your saved events are waiting for a quick check-in:

- **{{event_name_1}}** — {{event_date_1}}, {{venue_1}}
- **{{event_name_2}}** — {{event_date_2}}, {{venue_2}}

Before you make plans, double-check the date, venue, ticket source, delivery
method, and the all-in price at checkout. Open your saved events to pick up
where you left off.

— TicketScan

**Timing:** 10:00 a.m. recipient local time, with a maximum of one message per
14 days.

## Tier 3 — Win-back (14+ days inactive)

**Audience:** users confirmed inactive for 14+ days who have consented to
lifecycle email.

**Subject:** We saved your seat in the group chat

**Body:**

Hi {{first_name}},

It’s been a minute. Your saved event **{{event_name}}** at **{{venue}}** is
still in your list for **{{event_date}}**.

Come back to check the latest event details, onsale information, venue
guidance, and available ticket links. And when you shop, compare the all-in
price—because “$79” has a suspicious habit of becoming “$126” at checkout.

If you’re no longer planning to go, remove the event or unsubscribe below.

— TicketScan

**Timing:** 11:00 a.m. recipient local time; one win-back message, then
suppress for 30 days.

## Send controls

- Require active consent and suppression-list checks before sending.
- Do not send based on signup age alone; signup age is not inactivity.
- Add idempotency on `(user_id, campaign_tier, campaign_period)`.
- Record delivered, bounced, opened, clicked, unsubscribed, and suppressed
  outcomes.
