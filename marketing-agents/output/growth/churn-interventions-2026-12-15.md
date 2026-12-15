## Churn Intervention Drafts — 2026-12-15

Status: drafts only; **0 emails sent or queued**. The production admin API cannot identify inactive users by last visit, and there is no safe lifecycle-email queue or suppression endpoint. Do not substitute account creation date for last visit.

These drafts use only supported value: saved events, onsale/presale timing, venue guides, and links to ticket sources. They make no price, alert, trend, savings, or recommendation claims.

### Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your saved event is still one click away

**Preview:** Revisit the date, venue tips, and places to buy.

Hi [Name],

You saved **[Event]** at **[Venue]**. If you’re still considering it, your TicketScan list is a quick place to recheck the event date, onsale or presale timing, venue details, and available purchase links.

Before checkout, compare the all-in total and confirm the seat section and seller policy.

**[Review my saved event]**

No pressure. Remove it from your list if the plan changed.

— TicketScan

**Send timing:** Test 10:00–11:00 a.m. recipient local time. Suppress anyone who has visited, unsubscribed, bounced, or received a lifecycle email inside the cooldown window.

### Tier 2 — Value reminder (10–14 days inactive)

**Subject:** A quick cleanup for your ticket list

**Preview:** Keep the events you still want; clear out the rest.

Hi [Name],

You have **[X] saved events** in TicketScan. A two-minute list review can save future scrolling: keep the events you still want, check their dates and venues, and remove anything that no longer fits.

When you’re ready to buy, compare the final all-in total and watch for speculative listings.

**[Open my ticket list]**

— TicketScan

**Send timing:** Test 10:00–11:00 a.m. local time, with a 30-day contact cooldown.

### Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved your ticket list. You can keep it or clear it.

**Preview:** Your saved events are still there, along with the details you need next.

Hi [Name],

It’s been a while. Your saved events are still in TicketScan, with the dates, venues, onsale or presale details, venue guidance, and places to buy when you need them.

**[Review my saved events]**

If you’re done shopping, you can remove the list or unsubscribe below. We’d rather be useful than become inbox wallpaper.

— TicketScan

**Send timing:** Test 10:00–11:00 a.m. local time. Send once only, then suppress for 30 days unless the user returns and opts into another lifecycle message.

### Personalization fields required before sending

- `[Name]`: use a safe fallback such as “there”; the admin feed exposes email, not a display name.
- `[Event]`, `[Venue]`, `[X]`: derive from the user’s current watchlist at send time.
- `last_seen_at`: required for tier selection.
- Consent, unsubscribe, bounce, complaint, delivery, and prior-contact status: required for suppression.
