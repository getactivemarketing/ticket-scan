# CRO Handoffs — 2026-12-14

## Content Agent — copy needs

Use these valid themes:

- “Find upcoming events and see where to buy them.”
- “Know the public onsale and presale window.”
- “Save an event so its date, venue, and seller links are easy to revisit.”
- “Browse venue sections, capacity, and access tips before you go.”
- “Check the all-in price at checkout, compare fees, and beware of speculative listings.”

Requested copy:

1. Homepage hero variant: `Search events. Save what matters. Know when tickets go on sale.`
2. Anonymous-save dialog copy using the wording in the popup strategy.
3. Post-signup confirmation copy using the onboarding flow.
4. Newsletter module: `Get upcoming onsale dates in your inbox`.
5. Event-card detail-link label: `View event details`.
6. Seller-link microcopy: `Open [seller]` plus an external-link indicator.

Remove or flag copy that says “price alerts,” “price history,” “track prices,”
“best time to buy based on our data,” “buy now,” “wait,” “target price,” or
“when this drops.” Also review “compare prices” and “cheapest tickets” claims
where they imply a working price-comparison capability.

## Growth Agent — implementation handoff

Implement the three-step first-run flow in `cro-onboarding-flow-2026-12-14.md`.
Priorities:

1. restore event context from an anonymous save;
2. idempotently add the event after registration;
3. show a confirmation state before asking for preferences;
4. improve the empty-watchlist return path.

Keep the flow skippable, mobile-first, and free of price-alert language.

## Analytics Agent — measurement handoff

Implement and validate the typed event contract before interpreting any A/B
result. Minimum events:

`search_submit`, `search_results_loaded`, `event_detail_view`, `signup_start`,
`signup_complete`, `pending_save_started`, `pending_save_completed`,
`watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`,
`outbound_seller_click`, `onboarding_started`, `onboarding_step_completed`,
`onboarding_skipped`.

Reconcile events against backend rows for a controlled cohort. Do not send email
addresses, JWTs, target prices, or raw API responses. Report rates only after
reconciliation passes.

## Product / Frontend handoff

Before traffic experiments, quarantine stale price, trend, target, and alert
surfaces in compare, watchlist, and legacy components. The CRO test queue should
start with pending-save recovery, then homepage search CTA, and only later test
newsletter or exit-intent treatment once baseline instrumentation exists.
