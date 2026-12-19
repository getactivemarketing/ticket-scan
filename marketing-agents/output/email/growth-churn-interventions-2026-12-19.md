# Growth churn interventions — 2026-12-19

These are drafts only. No emails were queued or sent. The admin API exposes no
visit recency, no scoped lifecycle-email queue, and no reliable alert-engagement
data. Replace placeholders only after recipient eligibility, consent, and
suppression checks pass.

Price-tracking and alert language is intentionally excluded because that
product capability is currently down.

## Tier 1 — gentle nudge (7–10 days inactive)

**Subject:** Still planning {{event_name}}?

**Timing:** 10:00–11:00 AM recipient local time, once eligibility is verified.

Hi {{first_name}},

You saved **{{event_name}}** to TicketScan. If it is still on your calendar,
here’s a useful five-minute checklist: confirm the event date, review the venue
guide for seating notes, and compare the final all-in total before checkout.

Open your saved events: {{saved_events_url}}

— TicketScan

## Tier 2 — value reminder (10–14 days inactive)

**Subject:** Your saved events are still here

**Timing:** 10:00–11:00 AM recipient local time, no more than one send per
30-day suppression window.

Hi {{first_name}},

Your TicketScan list includes **{{saved_event_count}} saved event(s)**. We can
help you pick up where you left off: check onsale or presale timing, review the
venue guide, and follow the official purchase link when you’re ready.

Return to your saved events: {{saved_events_url}}

No fake urgency, no mystery math—just a cleaner way to shop for tickets.

— TicketScan

## Tier 3 — win-back (14+ days inactive)

**Subject:** We saved your ticket shortlist

**Timing:** Tuesday or Thursday at 10:00 AM recipient local time; one message,
then suppress for 30 days unless the user returns.

Hi {{first_name}},

You left **{{saved_event_count}} event(s)** in your TicketScan shortlist. Since
you were last here, the most useful next step is simple: check whether the
event is still on sale, verify the venue details, and compare the all-in cost
across the available purchase links.

Open your shortlist: {{saved_events_url}}

If your plans changed, you can ignore this—or unsubscribe below.

— TicketScan

## Send gate

Do not send any tier until the system can prove: last activity date, active
consent, unsubscribe suppression, idempotent delivery, and open/click outcomes.
Do not substitute price movement, price-drop, or alert claims for the missing
activity signal.
