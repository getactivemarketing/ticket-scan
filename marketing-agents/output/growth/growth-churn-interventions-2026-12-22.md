# Churn Intervention Drafts — 2026-12-22

These are drafts only. No users were emailed. The admin API does not expose a verified inactivity segment or a lifecycle-email queue, and the product-status file prohibits price-based claims.

## Tier 1 — Gentle nudge (7–10 days inactive)

**Subject:** A quick ticket-list check before your next outing

**Send timing:** Weekday late morning in the recipient’s local time, after consent and suppression checks.

**Body:**

Hi {{first_name}},

You saved {{event_name}} at {{venue}} for {{event_date}}. TicketScan can help you pick up where you left off: check the event’s onsale timing, venue guide, and official buying links in one place.

Take another look: {{event_url}}

— TicketScan

## Tier 2 — Value reminder (10–14 days inactive)

**Subject:** Your saved events are still one click away

**Send timing:** Weekday early evening in the recipient’s local time, with frequency caps.

**Body:**

Hi {{first_name}},

Your saved events are still waiting in your watchlist. We’ll keep the useful basics together — date, venue, onsale information, seating guidance, and official places to buy — so you don’t have to reconstruct the search from scratch.

Review your watchlist: {{watchlist_url}}

— TicketScan

## Tier 3 — Win-back (14+ days inactive)

**Subject:** We saved you a little ticket-search archaeology

**Send timing:** Tuesday or Wednesday late morning in the recipient’s local time, only after explicit marketing consent and suppression checks.

**Body:**

Hi {{first_name}},

It’s been a while. Your TicketScan watchlist still has {{event_count}} saved event{{plural}}. Come back to check what’s on sale, browse venue tips, and follow the official buying links when you’re ready.

Return to TicketScan: {{watchlist_url}}

No guilt, no confetti cannon — just your saved events, where you left them.

— TicketScan

## Data needed before sending

- A real `last_seen_at` or equivalent visit signal.
- Per-user consent, unsubscribe suppression, and frequency caps.
- Delivery/open/click/bounce/complaint tracking.
- A queued, idempotent send path with audit logging.
- Personalization sourced only from the user’s saved-event rows. Do not insert prices, price changes, alerts, or savings claims.
