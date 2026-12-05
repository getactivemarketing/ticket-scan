# Growth Churn Interventions — 2026-12-05

Prepared for the Email Agent. These are drafts only: no recipients were selected and no email was sent or queued. Visit recency, consent segmentation, suppression status, and delivery telemetry are not available in the current admin API.

All copy below avoids unavailable price, price-history, alert, and buy-timing claims. Replace bracketed fields only with verified user/event data.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your saved events are still here

**Send timing:** Tuesday or Wednesday, 10:00–11:00 AM recipient local time, after inactivity instrumentation exists.

Hi [first name],

You saved [event name] at [venue], and it’s still in your TicketScan list. When you’re ready, open it to check the event date, onsale details, venue guidance, and official ticket links in one place.

[View my saved events]

— TicketScan

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** A quick shortcut back to your ticket search

**Send timing:** Thursday, 10:00–11:00 AM recipient local time, after inactivity and consent checks exist.

Hi [first name],

Your saved list has [number] events ready to revisit. TicketScan helps you find the event details, venue information, onsale timing, and places to buy without starting the search from scratch.

Pick up where you left off: [View my saved events]

Tip: compare the final all-in price at checkout and watch for speculative listings before buying.

— TicketScan

## Tier 3 — Win-back (14+ days inactive)

**Subject:** Your TicketScan list is waiting

**Send timing:** Tuesday, 9:00–10:00 AM recipient local time, after consent, suppression, and delivery checks exist.

Hi [first name],

It’s been a while. Your saved events are still available, including [event name] at [venue]. You can use TicketScan to revisit dates, onsale information, venue guidance, and official places to buy.

[Return to my saved events]

If you’d rather not hear from us, [unsubscribe].

— TicketScan

## Operational recommendation

Do not repurpose `/api/admin/drip-run` for win-back. The endpoint can send real email, its returned pending window is capped, and today’s response shows 0 recorded sends with 20 pending users. Build or expose an idempotent, consent-aware lifecycle queue first.
