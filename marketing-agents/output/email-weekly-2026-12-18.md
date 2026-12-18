# TicketScan Email Marketing — Weekly Report

**Date:** 2026-12-18  
**Status:** Drafts ready for review; no emails sent and no production code changed.

## Executive summary

- The live admin API reports **8 active newsletter subscribers**, **283 registered users**, **263 watchlist items**, **0 active alerts**, and **0 triggered alerts**.
- `/api/admin/drip-stats` returned an empty array. The current schema records sends only; it does not record opens, clicks, conversions, bounces, or complaints. Open rate, CTR, conversion rate, and list-health engagement segments therefore cannot be calculated.
- The existing drip templates still make disabled price-tracking claims. Email 1 is the priority rewrite because it is the earliest and highest-reach touch, but this is a risk-based prioritization—not a measured weakest-performer result.
- No World Cup countdown should be sent: the 2026 tournament ended on July 19. The newsletter uses a retrospective venue/buying lesson instead.

## 1. Drip sequence audit

| Email | Scheduled | Current role | Live performance | Decision |
|---|---:|---|---|---|
| 1 | Day 3 | Watchlist and alerts | Unavailable; no sent rows | Rewrite first; remove alert/target-price claims |
| 2 | Day 7 | Best time to buy | Unavailable; no sent rows | Pause until delivery and measurement exist; current copy makes unsupported claims |
| 3 | Day 14 | Compare prices | Unavailable; no sent rows | Keep only as an event/seller-link explainer; remove cross-platform price claims |
| 4 | Day 21 | Venue guides | Unavailable; no sent rows | Safest current template; retain with factual venue links |
| 5 | Day 30 | Re-engagement | Unavailable; no sent rows | Rewrite CTA around event search and venue guides |

### Instrumentation blocker

The admin endpoint groups `drip_emails_sent` rows by email number. It cannot answer open rate, CTR, conversion rate, or delivery health. Before optimizing by performance, add message IDs plus provider delivery/open/click/bounce events and conversion events for registration, watchlist add, and outbound seller clicks.

### Email 1 rewrite — ready for code update

**Subject A:** Find your next event in one place  
**Subject B:** Your next ticket search starts here  
**Subject C:** Save the event details you keep coming back to  

**Preview text:** Search events, save the ones you care about, and check the venue before you buy.

```text
Hi there,

You signed up because there is probably an event you do not want to miss. TicketScan helps you find it, save the details, and follow the official event and seller links when you are ready to buy.

Three useful next steps:

1. Search by city, team, artist, or venue.
2. Add an event to your watchlist so the date and venue are easy to revisit.
3. Open the event page to check onsale or presale timing and available seller links.

One checkout habit worth keeping: compare the final all-in total, confirm the date and venue, and read the delivery and buyer-protection terms before paying. A low headline price is not always the lowest total.

[Search upcoming events →](https://www.ticketscan.io/dashboard)

If you are deciding between seats, our venue guides include section names, capacity, sightline notes, and practical arrival tips.

— The TicketScan Team
```

**Recommended send timing:** keep Day 3 for now. Do not change timing until send and engagement telemetry exists; changing both copy and timing would make the first valid test harder to interpret.

## 2. Weekly newsletter — ready for review

**Subject:** Five things worth checking before your next ticket purchase  
**Preview text:** Holiday events, venue guides, and the checkout details that matter most.

### This Week in Tickets

The holiday calendar is full of concerts, family shows, sports, museums, and seasonal performances. If you are buying for this week or planning ahead, start with the event date and venue, then follow the seller link through to the final checkout total.

### 🔥 Events to browse this week

These are current event listings surfaced by TicketScan’s deployed event search on December 18, 2026. Availability can change, so verify details on the seller page.

- **Christmas Spectacular Starring The Radio City Rockettes** — Radio City Music Hall, New York — [View listing →](https://www.ticketmaster.com/christmas-spectacular-starring-the-radio-city-new-york-new-york-12-18-2026/event/3C006457D1072082)
- **Disney On Ice presents Jump In** — Crypto.com Arena, Los Angeles — [View listing →](https://www.ticketmaster.com/event/Z7r9jZ1AAZJF3)
- **Miami Heat vs. LA Clippers** — Kaseya Center, Miami — [View listing →](https://www.ticketmaster.com/miami-heat-vs-la-clippers-miami-florida-12-18-2026/event/0D00650C8D3438B8)
- **UIC Flames Men’s Basketball v Charlotte** — Credit Union 1 Arena, Chicago — [View listing →](https://www.ticketmaster.com/uic-flames-mens-basketball-v-charlotte-chicago-illinois-12-18-2026/event/04006545B82C9FC3)
- **Jane Lynch’s A Swingin’ Little Christmas** — Blue Note Los Angeles — [View listing →](https://www.ticketweb.com/event/jane-lynchs-a-swingin-little-blue-note-los-angeles-tickets/14790673)

### 💡 Ticket Tip of the Week

Compare the all-in total—not just the first number you see. Before checkout, confirm the event date, venue, ticket delivery method, refund policy, and buyer protection. Be cautious with speculative listings that do not yet guarantee delivery.

### 🏟 World Cup 2026 update

The 2026 FIFA World Cup concluded on July 19 at MetLife Stadium. The tournament hub remains useful as a reference for the 16 host venues, seating sections, transportation notes, and match results. For future high-demand events, the same checklist applies: verify the venue, understand the seller’s protection policy, and review the final total before paying.

[Browse the World Cup venue guide →](https://www.ticketscan.io/world-cup-2026)

### From the Blog

**[World Cup 2026: Ticket Platform Buyer-Protection Guide](https://www.ticketscan.io/blog/world-cup-2026-final-platforms-compared-price-fees-protection)**  
The Final is over, but the guide’s practical lessons—use established sellers, read delivery terms, and verify the checkout total—carry forward to the next major event.

---

TicketScan.io · **Unsubscribe:** insert the recipient-specific unsubscribe URL before sending · [Browse events](https://www.ticketscan.io/dashboard)

## 3. New automated sequence: Post-signup activation

**Audience:** Registered users with no watchlist item.  
**Entry condition:** User account created; no watchlist row exists after signup.  
**Exit conditions:** User adds a watchlist item, unsubscribes, hard-bounces, or receives all three messages.  
**Primary success metric:** signup → first watchlist add within 7 days.  
**Secondary metrics:** email delivery, unique click-through to dashboard, event-detail views, and seller-link clicks.

### Email 1 — Day 1: Start with one event

**Subject:** Start with one event you care about  
**Preview:** Search by city, team, artist, or venue and save the details for later.

```text
Hi there,

The fastest way to make TicketScan useful is to start with one real event: a game, concert, show, or venue you already have in mind.

Search by city, team, artist, or venue. When you find the right listing, add it to your watchlist so the date, venue, and event details are easy to revisit.

[Find an event →](https://www.ticketscan.io/dashboard)

— The TicketScan Team
```

### Email 2 — Day 3: Make the details easier to revisit

**Subject:** Keep your event details in one place  
**Preview:** Your watchlist is a simple shortcut back to the events you are considering.

```text
Hi there,

Still deciding? Add the event to your TicketScan watchlist. It keeps the date and venue close at hand and gives you a quick path back to the event page and seller links.

Before buying, check the date, venue, delivery method, buyer-protection terms, and final all-in total.

[Open your dashboard →](https://www.ticketscan.io/dashboard)
```

### Email 3 — Day 7: Use the venue guide before checkout

**Subject:** The section name can change the whole experience  
**Preview:** Check the venue guide before choosing between similar-looking seats.

```text
Hi there,

Two listings can look similar until you check the building. TicketScan venue guides cover named sections, capacity, sightline notes, and arrival tips so you can make a more informed choice.

If you already know the venue, search it directly and save the event you are considering.

[Browse venue guides →](https://www.ticketscan.io/venues)
```

**Send logic:** Run once daily. Query registered users with no watchlist item, exclude users already sent the sequence number, and stop future messages as soon as a watchlist row is created. Do not send to newsletter-only subscribers unless they separately register.

## 4. List health and segmentation

Verified from the deployed admin API on 2026-12-18:

| Segment | Size | Confidence | Notes |
|---|---:|---|---|
| Active newsletter subscribers | 8 | High | `is_active = true` |
| Subscribed in last 30 days | 1 | High | Based on `subscribed_at`; not an engagement measure |
| Subscribed 31–60 days ago | 1 | High | Based on `subscribed_at` |
| Subscribed 60+ days ago | 6 | High | Based on `subscribed_at` |
| Opened in last 30 days | Unknown | None | No open telemetry in schema/API |
| At-risk: no opens 30–60 days | Unknown | None | Cannot calculate |
| Dormant: no opens 60+ days | Unknown | None | Cannot calculate |
| World Cup interested | Unknown | None | No verified page-visit/source segment; current active source list has no `world-cup` source |
| High-value users | Unknown | None | Admin totals are not user-level comparison/activity data |

### Source breakdown of active subscribers

- `site-footer`: 4
- `onsales`: 1
- `homepage`: 1
- `test`: 1
- `api-test`: 1

### Recommendations

1. Do not send a broad blast until the SMTP path and a recipient-specific unsubscribe link are tested; the current endpoint requires an `email` query parameter and the live drip table has zero recorded sends.
2. Remove or suppress test addresses (`test@example.com`, `api-test` source) before any production send.
3. Add provider delivery events and message IDs for delivered, opened, clicked, bounced, complained, and unsubscribed states.
4. Add first-party events for `signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, and `outbound_seller_click`; do not send email addresses, tokens, or price fields to analytics.
5. Keep source tags, but add a verified `world-cup` source only at an actual World Cup page signup or CTA.

## Handoffs

- **Content Agent (Agent 1):** Please prepare a factual lead magnet, “Ticket Buyer’s Checkout Checklist,” covering all-in totals, date/venue confirmation, delivery method, buyer protection, and speculative-listing warnings. Do not include disabled price-tracking claims.
- **CRO Agent (Agent 6):** Audit the registration-to-watchlist path and add a clear post-signup prompt that preserves the user’s event/search intent. Also verify newsletter unsubscribe behavior.
- **Growth Agent (Agent 8):** Define win-back triggers from verified activity events, not assumed opens. Start with 14+ days since last dashboard/watchlist activity, then suppress after unsubscribe, hard bounce, or a completed watchlist add.

## Source and limitations

- Live API checked: `/api/admin/newsletter`, `/api/admin/drip-stats`, and `/api/admin/stats` on 2026-12-18.
- Repository checked: `index.js`, `docs/HANDOFF.md`, and `marketing-agents/PRODUCT-STATUS.md`.
- The requested `email-sequence` and `cold-email` skills were not available in this session. This report uses the available project context and live API evidence instead.
- No price trend, price history, price-drop alert, target-price, or buy/wait/hold claims are used in public copy.
