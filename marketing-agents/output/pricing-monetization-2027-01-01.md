# TicketScan Pricing & Monetization — Recommendation — 2027-01-01

## Decision

Affiliate-first now, subscriptions later, advertising last.

| Path | Decision | Rationale |
|---|---|---|
| Affiliate links | Do now | Fits the existing free discovery and seller-link journey |
| Freemium subscription | Defer | No measured activation and no approved live premium benefit |
| Display/sponsored ads | Defer | 285 users and 8 active subscribers do not justify discovery friction |

## Near-term revenue work

1. Add consent-aware `outbound_seller_click` events with seller, page, event/venue identifier, and UTM fields.
2. Reconcile clicks with CJ reports and label links by surface, seller, and campaign.
3. Continue the TicketNetwork feed path; the prior report recorded about 1,000 clicks and no sales, so improve event-level destinations before scaling acquisition.
4. Keep affiliate disclosure visible beside outbound links.

## Future paid hypothesis

After first-save and return behavior are measurable, test roughly $5–$7/month or $49/year for a live convenience feature such as saved-event organization, exports, or priority support. Search, venue guides, event timing, and ordinary seller links remain free.

Do not price or promote unavailable price history, alerts, predictions, or buy recommendations.

## 30-day sequence

- Days 1–7: instrument signup, save, seller click, and UTM persistence.
- Days 8–14: measure activation and outbound intent by category and venue.
- Days 15–21: test seller-link placement and disclosure.
- Days 22–30: decide whether qualified click volume supports paid-feature research.
