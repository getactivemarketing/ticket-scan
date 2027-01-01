# Churn Intervention Drafts — 2027-01-01

Status: **draft only; 0 queued, 0 sent**.

The API does not expose last-seen/login timestamps, email engagement, or a dedicated win-back send endpoint. These drafts are therefore templates for the Email Agent, not an instruction to send. Product-status restrictions exclude price tracking, price alerts, price movement, price history, and buy/wait calls.

## Tier 1 — gentle nudge (7–10 days inactive)

**Subject:** Still deciding on {{event_name}}?

Hi {{first_name}},

You saved **{{event_name}}** to TicketScan. A quick return keeps the practical details together: the event date, onsale information, venue guide, and links to where tickets are available.

Check the event when you have a minute. And, as always, compare the final all-in price before buying.

— TicketScan

**Timing:** weekday late morning in the recipient’s local time.

## Tier 2 — value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

Hi {{first_name}},

Your TicketScan list includes **{{event_count}} saved events**. Open it to review upcoming dates, onsale details, venue information, and purchase links in one place.

Ticket-buying reminder: check fees at checkout, confirm the seller, and be cautious with speculative listings.

— TicketScan

**Timing:** Tuesday or Wednesday around lunchtime in the recipient’s local time.

## Tier 3 — win-back (14+ days inactive)

**Subject:** We saved your ticket shortlist

Hi {{first_name}},

Your TicketScan shortlist is still here. New events and onsale dates can change what is worth a look, so revisit **{{event_count}} saved events** and see the latest event, venue, and where-to-buy details.

No hype, no mystery math: just a cleaner way to get oriented before you buy.

— TicketScan

**Timing:** weekday early evening in the recipient’s local time.

## Safe-send requirements

- Add a real `last_seen_at` or equivalent activity signal before cohorting users.
- Confirm newsletter opt-in and unsubscribe suppression before sending.
- Use event and venue fields only; do not insert price movement, alert, or buy-timing claims.
- Send a small test cohort first and verify delivery, unsubscribe handling, and click instrumentation.
