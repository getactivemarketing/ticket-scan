# Churn Intervention Drafts — 2026-12-23

These are drafts only. No users were identified or contacted because the production API has no last-login/last-seen field, lifecycle-email queue, or delivery/suppression audit. Do not send until those controls exist.

All copy below uses only supported value: saved events, event dates, onsale timing, venue guidance, and official places to buy. It does not mention unavailable price tracking or alert functionality.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your saved event is still easy to find

**Send timing:** 10:00 AM recipient local time, once, with a 30-day cooldown.

**Body:**

Hi {{first_name}},

You saved **{{event_name}}** at **{{venue}}** for **{{event_date}}**. It’s still in your TicketScan watchlist, along with the event details and official places to buy.

Take another look when you have a minute: {{watchlist_url}}

If your plans changed, you can remove it. No hard feelings; ticket inboxes are already dramatic enough.

— TicketScan

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your watchlist has {{saved_event_count}} saved event{{plural_s}}

**Send timing:** 10:00 AM recipient local time, only after Tier 1 and with a 14-day suppression window.

**Body:**

Hi {{first_name}},

You have **{{saved_event_count}}** event{{plural_s}} saved in TicketScan. That list keeps the dates, venues, onsale timing, venue guidance, and official buying links in one place — useful when an event gets close and memory decides to take the day off.

Review your watchlist: {{watchlist_url}}

Keep the events you still want. Remove the rest. Your future self will appreciate the cleanup.

— TicketScan

## Tier 3 — Win-back (14+ days inactive)

**Subject:** Still going to {{event_name}}?

**Send timing:** 10:00 AM recipient local time, once after 14 days inactive, then a 30-day cooldown.

**Body:**

Hi {{first_name}},

You saved **{{event_name}}** at **{{venue}}** for **{{event_date}}**. If it’s still on your calendar, your TicketScan watchlist is the quickest way back to the event page, venue guide, onsale timing, and official buying links.

Open your saved events: {{watchlist_url}}

If you’re no longer interested, remove it and we’ll leave you to your excellent next plan.

— TicketScan

## Suppression and launch requirements

- Require a verified inactive-user signal; signup age alone is not inactivity.
- Suppress unsubscribed, bounced, complained, recently contacted, and recently active users.
- Generate per-user links with expiry and log delivery, open, click, bounce, complaint, and unsubscribe events.
- Enforce idempotency by user, tier, and campaign date before sending.
