## Email Agent Handoff — Re-engagement Templates — 2026-12-31

Status: **drafted for review, not sent**. The current admin API has no verified win-back send endpoint, and visit/email engagement telemetry is incomplete. Use only after a recipient qualifies through `last_seen_at` plus consent and deliverability checks.

These templates avoid price tracking, price history, alerts, price movement, and buy/wait language because those product claims are currently unavailable.

### Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your ticket shortlist is still here

Hi {{first_name}},

You saved {{event_count}} event{{event_plural}} on TicketScan. Your shortlist is still here whenever you’re ready to pick things back up.

We can help you find upcoming events, check onsale and presale dates, and see the venue details that are easy to miss when ticket pages get noisy.

**Return to your shortlist →** {{watchlist_url}}

No drama, no artificial countdown clock. Just your saved events, ready when you are.

— TicketScan

### Tier 2 — Value reminder (10–14 days inactive)

**Subject:** A 30-second ticket-search reset

Hi {{first_name}},

Ticket shopping gets messy fast. Here’s the quick reset:

1. Open your saved events.
2. Check the onsale or presale date.
3. Compare the all-in total before you buy.
4. Watch for speculative listings and read the delivery details.

Your TicketScan shortlist has {{event_count}} event{{event_plural}} waiting: {{event_names}}.

**Open my shortlist →** {{watchlist_url}}

— TicketScan

### Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved your shortlist. The internet saved its chaos.

Hi {{first_name}},

It’s been a minute. Your TicketScan account still has {{event_count}} saved event{{event_plural}}, including {{featured_event}}.

If your plans changed, no problem. Search for a new event, check a venue guide, or revisit the onsale calendar. When you do buy, compare the all-in price and be suspicious of listings that promise seats without clear delivery details.

**Start browsing upcoming events →** {{events_url}}

Welcome back whenever you’re ready.

— TicketScan

### Send and measurement notes

- Recommended send window: 10:00–11:00 recipient-local time.
- Suppress anyone who has unsubscribed, hard-bounced, complained, or received another retention message in the prior 7 days.
- Personalize only with verified saved-event data; never invent event changes or price movement.
- Measure delivery, opens, clicks, unsubscribes, and reactivation after telemetry exists.
