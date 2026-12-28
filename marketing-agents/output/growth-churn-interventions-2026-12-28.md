# Churn Intervention Drafts — 2026-12-28

Status: **draft only; nothing sent or queued**.

The admin API does not expose last-seen/login time, consent or suppression state, delivery/click telemetry, or an unsubscribe-event stream. No user can therefore be safely assigned to a churn tier today. These drafts avoid disabled product claims about price tracking, price history, price movement, price alerts, or buy signals.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Keep your next ticket search handy

Hi {{first_name}},

You saved {{event_count}} event{{event_plural}} on TicketScan. If you’re still planning to go, your saved events keep the date, venue, onsale details, and ticket links in one place.

Take another look: {{saved_events_url}}

No pressure—ticket planning is already enough of a sport.

— TicketScan

**Timing:** next weekday at 10:00 AM recipient-local time, only after consent and suppression checks pass.

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

Hi {{first_name}},

Your TicketScan saved events are still ready when you are. Check the event details, onsale timing, venue information, and places to buy before your plans get calendar-crushed.

Open your saved events: {{saved_events_url}}

— TicketScan

**Timing:** send once at 10:00 AM recipient-local time, with a seven-day suppression window.

## Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved your ticket-search shortcut

Hi {{first_name}},

It’s been a while. TicketScan is still useful when you want to find an event, check onsale details, or get oriented on a venue before buying.

Pick up where you left off: {{saved_events_url}}

If you’re done with TicketScan emails, you can unsubscribe here: {{unsubscribe_url}}

— TicketScan

**Timing:** one message at 10:00 AM recipient-local time; suppress further win-back sends for 30 days.

## Email Agent handoff

Before production use, add explicit consent/suppression lookup, an idempotency key per user and campaign tier, delivery logging, unsubscribe handling, and a dry-run preview. Do not reuse the old drip copy that promotes price alerts while product tracking is down.
