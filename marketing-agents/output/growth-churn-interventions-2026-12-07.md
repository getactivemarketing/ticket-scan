# Churn Intervention Drafts — 2026-12-07

Status: **draft only; nothing sent or queued**.

The admin API does not expose last-seen/login time, email consent history, suppression state, or delivery/click telemetry. No user can therefore be safely assigned to a churn tier today. These drafts intentionally avoid claims about price tracking, price history, price movement, price alerts, or buy/wait recommendations.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Keep your next ticket search handy

Hi {{first_name}},

You saved {{event_count}} event{{event_plural}} on TicketScan. If you’re still planning to go, your saved events keep the date, venue, onsale details, and ticket links in one place.

Take another look: {{saved_events_url}}

No pressure—ticket planning is already enough of a sport.

— TicketScan

**Timing:** next weekday at 10:00 AM recipient-local time, after consent and suppression checks pass.

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

Hi {{first_name}},

Your TicketScan saved events are still ready when you are. Check the event details, onsale timing, venue information, and official places to buy before your plans get calendar-crushed.

Open your saved events: {{saved_events_url}}

— TicketScan

**Timing:** once at 10:00 AM recipient-local time, with a seven-day suppression window.

## Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved your ticket-search shortcut

Hi {{first_name}},

It’s been a while. TicketScan is still useful when you want to find an event, check onsale details, or get oriented on a venue before buying.

Pick up where you left off: {{saved_events_url}}

If you’re done with TicketScan emails, you can unsubscribe here: {{unsubscribe_url}}

— TicketScan

**Timing:** one message at 10:00 AM recipient-local time; suppress further win-back sends for 30 days.

## Production handoff requirements

Before sending, add explicit consent/suppression lookup, an idempotency key per user and tier, delivery logging, unsubscribe handling, and a dry-run preview. Do not use the legacy drip copy that promotes price alerts while product tracking is down.

