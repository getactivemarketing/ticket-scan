# Growth Churn Interventions — 2026-12-04

Status: drafts only. Nothing was sent or queued. There is no reliable last-seen field, lifecycle-email queue, consent segment, suppression check, or delivery/click telemetry. The current drip backlog must not be used as a substitute for targeted win-back delivery.

All copy below avoids unavailable price-tracking, price-history, alert, and buy-timing claims.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your saved events are still here

Hi {{first_name}},

You saved {{event_count}} event{{plural}} on TicketScan. They’re still together in your saved events, with the date, venue, onsale details, venue guidance, and official ticket links in one place.

When you’re ready, take another look: [Open my saved events]({{saved_events_url}})

— TicketScan

Send timing: hold until inactivity, consent, and suppression are verifiable; then test 10:00 a.m. recipient local time.

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** A cleaner way to pick up your ticket search

Hi {{first_name}},

Your TicketScan list has {{event_count}} saved event{{plural}}. Before buying, check the onsale or presale timing, compare the all-in total at checkout, and use the official ticket link for the event you want.

Your saved events are ready when you are: [Review my list]({{saved_events_url}})

— TicketScan

Send timing: hold until inactivity, consent, suppression, and deliverability are verifiable; then test 10:00 a.m. recipient local time.

## Tier 3 — Win-back (14+ days inactive)

**Subject:** We kept your ticket list warm

Hi {{first_name}},

No guilt trip—ticket buying is already enough of a contact sport. Your {{event_count}} saved event{{plural}} remain available, along with venue guides, onsale details, and official places to buy.

Come back when the timing is right: [Open TicketScan]({{saved_events_url}})

If you’d rather not hear from us, unsubscribe here: {{unsubscribe_url}}

— TicketScan

Send timing: hold until inactivity, consent, suppression, and deliverability are verifiable; then test 10:00 a.m. recipient local time.

## Delivery guardrails

- Do not send to a user based on signup age alone; signup age is not inactivity.
- Suppress unsubscribed, hard-bounced, and recently contacted recipients.
- Populate `event_count` only from the user’s saved-event rows; do not call them “price alerts” or “tracked prices.”
- Add a real unsubscribe URL before any send.
- Log message ID, delivery, bounce, open, click, unsubscribe, and saved-event return events.
