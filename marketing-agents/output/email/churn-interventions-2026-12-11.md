# Churn intervention drafts — 2026-12-11

Status: **prepared, not queued or sent**.

The production API has no last-visit field, no reliable inactivity segment, and no lifecycle-email queue. The drafts below are therefore templates for the Email Agent, not a send instruction. They intentionally avoid price, alert, savings, and price-history claims because those product capabilities are currently unavailable.

## Tier 1 — gentle nudge (7–10 days inactive)

**Subject:** Your saved events are still on your radar

**Send timing:** 11:00 a.m. recipient local time, once `last_seen_at` and consent are verified.

Hi {{first_name}},

You saved these events on TicketScan:

{{saved_event_list_with_dates_and_venues}}

A quick check-in can save you a last-minute scramble. TicketScan can help you find the event, see where tickets are available, and keep the important onsale details in one place.

{{primary_event_link}}

— TicketScan

P.S. Compare the all-in total before checkout. The ticket price is only the opening act; fees get the encore.

## Tier 2 — value reminder (10–14 days inactive)

**Subject:** A quick check on {{event_count}} saved event{{plural}}

**Send timing:** 11:00 a.m. recipient local time, after confirming the saved events are still upcoming.

Hi {{first_name}},

You have {{event_count}} upcoming event{{plural}} saved in TicketScan. The next useful step is a two-minute check of dates, onsale timing, venue details, and the current places to buy:

{{saved_event_list_with_dates_venues_and_links}}

If your plans changed, remove anything you no longer need. If they did not, this is a good moment to review the venue guide and confirm the all-in ticket total before checkout.

{{watchlist_link}}

— TicketScan

## Tier 3 — win-back (14+ days inactive)

**Subject:** A low-pressure ticket-planning reset

**Send timing:** 11:00 a.m. recipient local time, only after an inactivity segment and suppression check exist.

Hi {{first_name}},

We have not seen you in a while. Your saved events are still available to review:

{{saved_event_list_with_dates_and_venues}}

TicketScan is useful when you want to rediscover an event, check onsale or presale timing, compare where to buy, or get practical venue tips before committing. No dramatic countdown, no mystery math — just a cleaner way to plan.

{{watchlist_link}}

If you no longer want these emails, {{unsubscribe_link}}.

— TicketScan

## Queueing requirements

Before any send: add `last_seen_at`/activity instrumentation; verify consent and suppression state; render event dates as calendar dates; include an unsubscribe link; cap frequency; and record delivery, bounce, open, click, and unsubscribe outcomes. Do not use the existing `/api/admin/drip-run` as a win-back queue without a human-approved, rate-limited test.
