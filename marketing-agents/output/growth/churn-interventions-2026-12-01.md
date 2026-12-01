# Churn Intervention Drafts — 2026-12-01

No emails were sent. The live API does not expose last-visit data or a lifecycle-email queue, so these are drafts for Email Agent 5. Suppress unsubscribed contacts and require an auditable send path before delivery.

## Tier 1 — Gentle nudge, 7–10 days inactive

**Subject:** Your ticket list is waiting for you

Hi {{first_name}},

You saved {{event_name}} at {{venue}}. TicketScan can keep the event details together so you can check the onsale time, venue guide, and official purchase links when you’re ready.

[Review my saved event]

No hype, no mystery fees: compare the all-in total before you buy, and be wary of listings that do not clearly say where the tickets come from.

— TicketScan

**Recommended timing:** weekday early evening in the recipient’s local time.

## Tier 2 — Value reminder, 10–14 days inactive

**Subject:** A quick check on {{event_name}}

Hi {{first_name}},

Your saved event is still in your ticket list. Before you buy, check the onsale or presale timing, review the venue’s seating guide, and open the purchase links to compare the final checkout total.

[Open my ticket list]

Ticket buying is already complicated. Your email should not be.

— TicketScan

**Recommended timing:** Tuesday or Wednesday, 10:00–11:00 AM local time.

## Tier 3 — Win-back, 14+ days inactive

**Subject:** Still looking for the right seats?

Hi {{first_name}},

We saved {{event_name}} so it is easy to find again. TicketScan also has venue guides with seating sections, capacity, and practical tips for planning the night.

[Return to TicketScan]

If your plans changed, you can leave your ticket list alone or remove the event anytime. Either way, check the all-in price before checkout and avoid speculative listings.

— TicketScan

**Recommended timing:** Sunday afternoon in the recipient’s local time.

## Personalization fields

Use only verified fields: `first_name` if available, `event_name`, `event_date`, `venue`, and a working event/list URL. Do not insert price movements, savings claims, alert status, or “we noticed you haven’t logged in” until the relevant instrumentation exists.
