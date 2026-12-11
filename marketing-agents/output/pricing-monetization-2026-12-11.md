# TicketScan Pricing & Monetization — Recommendation — 2026-12-11

## Decision

Use an affiliate-first model now. Defer freemium and paid subscriptions until the product has a measurable activation loop and a reliable paid benefit. Keep advertising last because the audience is small and ads would tax the discovery experience before seller attribution is understood.

## Path comparison

| Path | Recommendation | Why |
|---|---|---|
| Affiliate links | Do now | Fits the current free product and aligns revenue with outbound ticket intent |
| Freemium subscription | Defer | Current proposed premium benefits depend on unavailable pricing systems |
| Display/sponsored ads | Defer | 282 users and 8 active subscribers do not justify attention cost yet |

## Affiliate plan

1. Repair first-party `outbound_seller_click` tracking with event ID, seller, page path, and UTM fields; never include JWTs or email addresses.
2. Reconcile clicks with affiliate-network reports and label links by source/campaign.
3. Continue the TicketNetwork/CJ feed path in `docs/affiliate-programs-2026-10.md`.
4. Keep seller disclosure visible near outbound links.
5. Judge success by qualified click rate, conversion rate where available, commission per active user, and revenue per content surface.

## Future paid tier hypothesis

Only test a paid tier after the free loop is measured and the benefit is live. A plausible first test is $5–$7/month or $49/year for convenience features such as unlimited saved events, enhanced event organization, and priority support. Do not put search, basic event discovery, venue guides, onsale/presale information, or ordinary seller links behind a paywall.

Do not price or advertise extended price history, instant price alerts, predictions, or buy recommendations until the underlying feeds are operational and approved.

## 30-day sequence

- Days 1–7: ship click attribution and seller-link reconciliation.
- Days 8–14: measure activation and outbound intent by event category and venue.
- Days 15–21: run a small affiliate link-placement test.
- Days 22–30: decide whether traffic and qualified clicks justify a paid-feature discovery survey.

