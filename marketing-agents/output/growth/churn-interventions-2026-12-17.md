# Churn Intervention Drafts — 2026-12-17

Drafts for Email Agent review; **not queued or sent**. The current API cannot identify users by visit inactivity, and no targeted-email queue exists. Personalize only with verified saved-event data, venue facts, onsale information, and purchase links. Do not mention price movement, savings, alerts, or price recommendations.

## Tier 1 — Gentle nudge (7–10 days inactive, after inactivity is confirmed)

**Subject:** Still planning {{event_name}}?

Hi {{first_name}},

You saved **{{event_name}}** at **{{venue}}**, so here’s a useful nudge: it’s scheduled for **{{event_date}}**. TicketScan keeps the event details, onsale timing, venue guide, and buying links together so you can pick up where you left off.

[Review your saved event]

Before buying, check the final all-in price, confirm the date and venue, and read the seller’s policies.

— TicketScan

**Timing:** weekday late morning in the recipient’s local time. Send only with valid consent and suppression checks.

## Tier 2 — Value reminder (10–14 days inactive, after inactivity is confirmed)

**Subject:** Your saved events are still here

Hi {{first_name}},

Your TicketScan watchlist has **{{event_count}}** saved event(s), including **{{event_names}}**. The useful bits are still in one place: dates, venues, onsale details, venue guides, and where to buy.

[Review your saved events]

Ticket-buying rule of thumb: compare the all-in price, check the seller’s policies, and be skeptical of speculative listings.

— TicketScan

**Timing:** Tuesday or Wednesday late morning in the recipient’s local time.

## Tier 3 — Win-back (14+ days inactive, after inactivity is confirmed)

**Subject:** We saved your seat in the tabs

Hi {{first_name}},

It’s been a while. Your saved events are still waiting in TicketScan, including **{{event_names}}**. Dates, onsale windows, and available listings can change, so a quick check now may save you a last-minute scramble.

[Return to TicketScan]

Use an official seller or a clearly identified marketplace, confirm the exact venue and date, and look at the final all-in price before paying.

— TicketScan

**Timing:** weekday early evening in the recipient’s local time, with a frequency cap and clear unsubscribe link.

## Send guardrails

- Do not send until `last_seen_at` or equivalent inactivity evidence exists.
- Suppress unsubscribed, bounced, complained, or recently contacted users.
- Make queueing idempotent by user, tier, and campaign version.
- Use only verified event, venue, onsale, and outbound-link fields.
