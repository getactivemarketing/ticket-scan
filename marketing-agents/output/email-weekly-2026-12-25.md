# TicketScan Email Marketing — Weekly Report

**Date:** 2026-12-25  
**Status:** Drafts ready for review; no emails sent and no production code changed.

## Executive summary

- Live admin totals: **284 registered users**, **265 watchlist items**, **8 active newsletter subscribers**, **0 active alerts**, **0 triggered alerts**, and **0 recorded drip sends**.
- The drip endpoint still records send rows only. It does not record delivery, opens, clicks, conversions, bounces, complaints, or unsubscribes. No email can be named the measured weakest performer; the rewrite below is a risk-based choice of Email 1, the earliest and highest-reach touch.
- Existing price-alert and price-history language must stay out of public email until the product-status restriction is removed. The copy below uses event discovery, watchlists, onsale/presale details, venue guides, seller links, and checkout-safety advice only.
- No broad blast or drip run was triggered. The live pending queue contains 20 users, but the current runner can send to real inboxes without the measurement and suppression controls needed for a safe launch.

## 1. Drip sequence audit

| Email | Schedule | Live performance | Decision |
|---|---:|---|---|
| 1 | Day 3 | Unavailable; no recorded sends | Rewrite first; remove disabled alert language |
| 2 | Day 7 | Unavailable; no recorded sends | Pause until send and engagement telemetry exists |
| 3 | Day 14 | Unavailable; no recorded sends | Keep only as a checkout/details explainer |
| 4 | Day 21 | Unavailable; no recorded sends | Safest current role; emphasize venue guides |
| 5 | Day 30 | Unavailable; no recorded sends | Rewrite later around event discovery and return visits |

Required before performance optimization: recipient-level campaign IDs, provider message IDs, delivery/open/click/bounce/complaint events, unsubscribe suppression, and conversion events for event views, watchlist adds, and outbound seller clicks.

### Optimized Email 1 — ready for code update

**Timing:** Keep Day 3 until valid send data exists. Changing timing and copy simultaneously would make the first test harder to interpret.

**Subject A:** Find your next event in one place  
**Subject B:** Your next ticket search starts here  
**Subject C:** Save the event details you keep coming back to  

**Preview:** Search events, save the ones you care about, and check the venue before you buy.

```text
Hi there,

You signed up because there is probably an event you do not want to miss. TicketScan helps you find it, save the details, and follow the official event and seller links when you are ready to buy.

Three useful next steps:

1. Search by city, team, artist, or venue.
2. Add an event to your watchlist so the date and venue are easy to revisit.
3. Open the event page to check onsale or presale timing and available seller links.

One checkout habit worth keeping: compare the final all-in total, confirm the date and venue, and read the delivery and buyer-protection terms before paying. A low headline amount is not always the lowest total.

[Search upcoming events →](https://www.ticketscan.io/dashboard)

If you are deciding between seats, our venue guides include section names, capacity, sightline notes, and practical arrival tips.

— The TicketScan Team

If you no longer want these emails, {{unsubscribe_link}}.
```

## 2. Weekly newsletter

The complete send-ready draft is in [newsletter-2026-12-25.md](newsletter-2026-12-25.md).

It uses three live event listings returned by the deployed event search on December 25, 2026 and excludes a stale past-date result returned by the API. Availability, fees, and seller terms must be verified on the destination page immediately before sending.

## 3. New sequence

This week’s sequence is **Post-signup activation** for registered users who have not yet added a watchlist item. The full copy and logic are in [post-signup-activation-2026-12-25.md](post-signup-activation-2026-12-25.md).

The sequence deliberately replaces the requested price-alert language with event search, watchlist utility, venue guidance, onsale details, and checkout verification.

## 4. List health

| Segment | Size | Confidence | Notes |
|---|---:|---|---|
| Active newsletter subscribers | 8 | High | `is_active = true` |
| Registered users | 284 | High | Admin stats |
| Watchlist items | 265 | High | These are saved items, not price-tracked events |
| Opened in last 30 days | Unknown | None | No open telemetry |
| At-risk: no opens 30–60 days | Unknown | None | Cannot calculate |
| Dormant: no opens 60+ days | Unknown | None | Cannot calculate |
| World Cup interested | Unknown | None | No verified page-visit or campaign-source field |
| High-value users | Unknown | None | No reliable comparison/outbound-click activity field |

### Active subscriber sources

- `site-footer`: 4
- `api-test`: 1
- `homepage`: 1
- `onsales`: 1
- `test`: 1

Recommendations:

1. Suppress or remove the two test-source records before any production send, after confirming they are not real subscribers.
2. Do not call `/api/admin/drip-run` until consent, unsubscribe, bounce/complaint suppression, and idempotent send recording are verified.
3. Add provider delivery telemetry and first-party conversion events before judging subject lines or timing.
4. Keep source tags, and add a verified World Cup segment only from an explicit World Cup page signup or CTA.

## Handoffs

- **Content Agent:** Create a factual “Ticket Buyer’s Checkout Checklist” lead magnet covering all-in totals, date/venue confirmation, delivery method, buyer protection, and speculative-listing warnings.
- **CRO Agent:** Audit registration → first event search → watchlist add and verify recipient-specific unsubscribe behavior.
- **Growth Agent:** Define win-back from verified last activity, not assumed opens; suppress after unsubscribe, hard bounce, complaint, or completed watchlist add.

## Limitations

The requested `email-sequence` and `cold-email` skills were not available in this environment. This report uses repository guidance plus live admin/event API checks. No public copy makes price-tracking, price-history, alert, trend, or buy/wait/hold claims.
