# Growth Churn Interventions — 2026-12-30

Status: **drafts only; 0 queued, 0 sent**.

Eligibility cannot currently be verified because the API has no visit timestamp or email-engagement events. These are safe copy drafts for the Email Agent after instrumentation and sending health are repaired. They intentionally avoid price movement, price alerts, price history, buy timing, and unsupported personalization.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** Your saved events are still here

**Body:**

Hi {{first_name}},

You saved {{event_name}} on TicketScan. When you’re ready to pick the thread back up, your list keeps the event date, onsale details, venue information, and links to official ticket sellers together.

You can also browse the venue guide before you buy — useful when “great seats” is doing suspiciously vague marketing work.

Keep browsing: {{watchlist_url}}

— TicketScan

**Timing proposal:** send once, during the recipient’s local late-morning window. Do not send until last-seen eligibility exists.

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** A quicker way back to your ticket search

**Body:**

Hi {{first_name}},

Your TicketScan list has {{watchlist_count}} saved event{{plural}}. It’s still the fastest place to find the date, onsale information, venue guide, and ticket links you were comparing.

Before buying, check the all-in total, confirm the seller, and be wary of listings that promise seats without saying where those seats actually are. Ticket buying should not require detective certification.

Open your list: {{watchlist_url}}

— TicketScan

**Timing proposal:** send once, 24–48 hours after the user crosses the verified 10-day inactivity threshold.

## Tier 3 — Win-back (14+ days inactive)

**Subject:** Still looking for tickets? Your list is waiting

**Body:**

Hi {{first_name}},

It’s been a while. Your saved events are still in TicketScan, along with their dates, onsale details, venue guidance, and links out to ticket sellers.

If your plans changed, no problem — remove anything stale. If they didn’t, start with one event and verify the final total at checkout before you commit.

Return to TicketScan: {{watchlist_url}}

— TicketScan

**Timing proposal:** one send after 14 verified inactive days, with a 30-day suppression window. Do not use “we miss you” or a new-feature claim unless the product actually supports it.

## Sending guardrails

- Do not trigger `/api/admin/drip-run` as a win-back mechanism; it has a backlog and no safe preview path.
- Add verified `last_seen_at`, unsubscribe-event logging, and send/open/click/bounce telemetry before automating these tiers.
- Suppress users who unsubscribed, hard-bounced, or received another lifecycle email inside the suppression window.
