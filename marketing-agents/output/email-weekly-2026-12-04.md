# TicketScan Email Marketing — Weekly Report — 2026-12-04

**Status:** Drafts ready for review; no emails sent and no code changed.

## Data and product-status notes

- Production admin stats: **279 registered users**, **261 watchlist rows**, **36 favorites**, **8 total newsletter subscribers**, **8 active subscribers**.
- Drip stats returned **no sent rows**. The endpoint returned 20 pending users, but it does not expose opens, clicks, conversions, bounces, or last activity.
- The API cannot size active, at-risk, dormant, World Cup-interest, or high-value segments reliably. Those labels below are proposed rules, not measured counts.
- No public copy below claims price tracking, price history, price movement, alerts, target prices, or buy/wait recommendations.
- The event cards in the newsletter were returned by the deployed event-search API for December 4, 2026. Recheck availability and dates immediately before sending.

## 1. Drip sequence review and optimization

### Performance finding

There is no defensible weakest-performing email: the production endpoint has no sent rows and no engagement telemetry. The first remediation target is **Email 1**, because it is the earliest message and currently contains unsupported product promises. The remaining four templates also need a status-safe rewrite before the campaign resumes.

### Subject-line test for Email 1

1. **Find your next event in a few minutes** — recommended
2. **Your ticket search starts here**
3. **A simpler way to plan your next night out**

**Recommended preview:** Search upcoming events, check onsale details, and save the ones you may want to revisit.

### Replacement body copy — Email 1 / Day 3

Hi there,

You signed up for TicketScan. The fastest way to get value from it is to start with one event you genuinely want to attend.

Search by city, artist, team, venue, or category. Each event page brings together the key details to check before you buy:

- event date and time
- venue and seating guidance
- onsale or presale information when available
- links to the places selling tickets

When you find something worth revisiting, save it to your watchlist so the event is easy to find again.

Before checkout, compare the final all-in total, confirm the seat or admission type, and read the delivery and buyer-protection terms. A low headline number is not the same thing as a low total.

**CTA:** Find an event

**CTA URL:** https://www.ticketscan.io/dashboard

— The TicketScan team

**Timing recommendation:** Keep Day 3 for now. After tracking is added, test Day 2 versus Day 3; do not change timing based on the current empty dataset.

## 2. Weekly newsletter — ready for send

See the standalone draft at [newsletter-2026-12-04.md](newsletter-2026-12-04.md).

## 3. New sequence — post-signup activation

See the standalone sequence brief at [sequence-post-signup-activation-2026-12-04.md](sequence-post-signup-activation-2026-12-04.md).

## 4. List health and segmentation

### Measured

| Segment or metric | Size | Confidence |
|---|---:|---|
| Total newsletter subscribers | 8 | Direct API count |
| Active newsletter subscribers | 8 | Direct API count; `is_active = true` |
| Unsubscribed subscribers | 0 | Direct API count; historical suppression is not available |
| Registered users | 279 | Direct API count |
| Watchlist rows | 261 | Direct API count; not a price-tracking count |
| Favorites | 36 | Direct API count |
| Drip sends recorded | 0 | Direct API response |
| Open/click/conversion data | Not available | No telemetry fields or endpoint |

### Proposed segments — not currently measurable

- **Active users:** users with a site session or email open in the last 30 days. Add `last_seen_at` and email event data before sizing.
- **At-risk:** no session or open for 30–60 days.
- **Dormant:** no session or open for 60+ days.
- **World Cup interested:** newsletter source or page-view event tied to World Cup pages. The current subscriber endpoint has source but no page-view linkage.
- **High-value:** two or more watchlist rows, or repeated event-detail/outbound clicks. Watchlist count is available only as an aggregate admin metric, not joined to newsletter recipients.

### List-health actions

1. Do not remove addresses based on guesses. The current API has no bounce feed or validation result.
2. Suppress hard bounces from the email provider and store `bounced_at` plus `bounce_reason`.
3. Add signed unsubscribe links to every send and preserve suppression history.
4. Add provider webhooks for delivered, opened, clicked, bounced, and complained events.
5. Add consent/source timestamps and a recipient-level campaign log before sending targeted blasts.

## 5. Handoffs

- **Content Agent (Agent 1):** no lead-magnet request this week. A useful next asset would be a one-page “Ticket checkout checklist” covering fees, delivery, seat/admission type, seller identity, and buyer protection.
- **CRO Agent (Agent 6):** audit the post-signup path from registration to first event search and watchlist add; the current email system has no conversion telemetry.
- **Growth Agent (Agent 8):** win-back copy can be prepared, but recipient selection is blocked until last-seen and email-engagement fields exist. Do not infer churn from signup age alone.

## Pre-send checklist

- Recheck all four event records, dates, venues, and event links.
- Send only to the 8 active, consented subscribers after consent is verified.
- Replace `{{unsubscribe_url}}` with a signed per-recipient URL.
- Exclude QA and test addresses.
- Confirm the World Cup paragraph is framed as venue guidance, not a current ticket-sales update.
