# TicketScan Pricing & Monetization — Recommendation — 2026-12-18

## Decision

Affiliate-first now; subscriptions later; advertising last.

| Path | Decision | Rationale |
|---|---|---|
| Affiliate links | Do now | Matches existing free discovery and seller-link behavior |
| Freemium subscription | Defer | Activation is not measured and proposed pricing features are unavailable |
| Display/sponsored ads | Defer | 283 users and 8 active newsletter subscribers do not justify degrading discovery |

## Affiliate work

1. Add consent-aware `outbound_seller_click` events with event ID, seller, page, and UTM fields.
2. Reconcile clicks with affiliate reports and label links by page, campaign, and seller.
3. Continue the TicketNetwork/CJ feed path in `docs/affiliate-programs-2026-10.md`.
4. Keep affiliate disclosure visible beside outbound links.
5. Judge by qualified click rate, conversion where available, commission per active user, and revenue per content surface.

## Future paid-tier hypothesis

After activation and attribution are reliable, test $5–$7/month or about $49/year for convenience features such as unlimited saved events, organization tools, and priority support. Keep search, event discovery, venue guides, onsale/presale details, and ordinary seller links free.

Do not put price history, alerts, predictions, or buy recommendations on a pricing page until those systems are operational and approved.

## 30-day sequence

- Days 1–7: instrument signup, save, seller click, and UTM persistence.
- Days 8–14: measure activation and outbound intent by category and venue.
- Days 15–21: test seller-link placement and disclosure.
- Days 22–30: decide whether qualified click volume justifies paid-feature research.
