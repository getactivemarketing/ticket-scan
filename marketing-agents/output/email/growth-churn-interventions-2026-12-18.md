## Growth retention intervention drafts — 2026-12-18

These are send-ready drafts, not queued sends. No live email was sent: the
admin API has no scoped lifecycle-email queue, visit recency is unavailable,
and price tracking/alerts are currently down. Do not add price movement,
price-drop, buy/wait, or target-price language.

### Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Still planning {{event_name}}?

Hi {{first_name}},

You saved {{event_name}} at {{venue}} in your TicketScan watchlist. We kept the
event details handy so you can pick up where you left off.

Check the date, venue guide, onsale timing, and official places to buy before
you make plans. Ticket fees have a talent for appearing late, so compare the
all-in total before checkout.

[View {{event_name}}]

— TicketScan

**Send timing:** Weekday early evening in the recipient’s local timezone.

### Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

Hi {{first_name}},

Your TicketScan watchlist has {{watchlist_count}} saved event{{plural}}:
{{event_list}}.

If you’re still deciding, use the event pages to confirm the date, venue, and
onsale details, then compare the all-in cost at checkout. If the plan changed,
you can remove anything that is no longer relevant.

[Open my watchlist]

No mystery fees. No dramatic monologue. Just the details you need before buying.

— TicketScan

**Send timing:** Tuesday or Wednesday morning, recipient local time.

### Tier 3 — Win-back (14+ days inactive)

**Subject:** A quick check-in on your TicketScan watchlist

Hi {{first_name}},

It’s been a while. You saved {{watchlist_count}} event{{plural}}, including
{{top_event_name}}. TicketScan can still help you find the event page, venue
details, onsale timing, and official places to buy.

Before purchasing, check the final all-in price and watch for speculative
listings. If you’re done planning, no hard feelings—unsubscribe below or clear
your watchlist.

[Return to my watchlist]

— TicketScan

**Send timing:** One weekday afternoon, recipient local time, with a strict
frequency cap and suppression check.

### Personalization and safety rules

- Populate only from the user’s saved event name, venue, event date, onsale
  timing, and official outbound links.
- Suppress unsubscribed users and anyone already contacted in the same
  intervention window.
- Do not infer inactivity from signup age; wait for a real `last_seen_at` or
  equivalent activity signal.
- Record delivery, bounce, unsubscribe, and click outcomes before evaluating
  the drafts.
