# CRO Handoffs — 2026-12-07

## Content Agent

Safe copy themes:

- “Find upcoming events and see where to buy them.”
- “Know the public onsale and presale window.”
- “Save an event so its date, venue, and seller links are easy to revisit.”
- “Use the all-in price at checkout, compare fees, and beware of speculative listings.”

Replace or flag copy that says “price alerts,” “price history,” “track prices,” “best time to buy based on our data,” “buy now,” “wait,” “target price,” or “when this drops.”

Newsletter CTA recommendation: “Get upcoming onsale dates in your inbox” with body copy about onsale/presale dates, venue guides, and ticket-buying tips.

## Growth Agent

Implement the three-step first-run flow in `onboarding-flow-2026-12-07.md`. Prioritize restoring the event context from an anonymous save action, then the empty-watchlist completion card. Keep the first-run experience skippable and mobile-first.

## Analytics Agent

Implement the typed event contract before interpreting any A/B result. Minimum events: `search_submit`, `signup_start`, `signup_complete`, `event_detail_view`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, `outbound_seller_click`, and onboarding events.

Reconcile events against backend records for a test cohort. Do not send email addresses, JWTs, target prices, or raw API responses to GTM. Report rates only after reconciliation passes.
