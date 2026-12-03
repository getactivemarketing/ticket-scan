# Tracking Validation Log — 2026-12-03

## Result

**FAIL — GTM loads, but conversion and attribution events remain unverified/missing.**

## Checks

| Check | Result | Evidence |
|---|---|---|
| GTM loading on homepage | PASS for presence | Deployed homepage HTML contains `GTM-T476F9S4`, `dataLayer`, and the GTM script/ noscript references. |
| Signup event | FAIL / unverified | No explicit `dataLayer.push`, `gtag`, or typed signup event found in frontend source. Admin activity shows one signup, but that is not analytics instrumentation. |
| Watchlist-add event | FAIL / unverified | Watchlist API/activity exists; no named analytics event found. |
| Price-comparison event | FAIL / unverified | Compare API exists; no named frontend analytics event found. Price comparison is also currently affected by the known price-data outage. |
| Newsletter-subscribe event | FAIL / unverified | Subscribe API exists; no named analytics event found. |
| New-page tracking | FAIL / unverified | No route-level event coverage or GA4 export is available to reconcile pages. |
| UTM capture | FAIL | No first-touch/last-touch persistence or attribution fields were found. |
| Cross-domain tracking | UNVERIFIED | Vercel frontend and Railway API are separate origins; no documented linker/session strategy was found. |

## Live endpoint spot-check

- `/api/admin/stats`: HTTP 200; 279 users, 261 watchlist items, 8 active subscribers.
- `/api/admin/alerts`: HTTP 200; empty result.
- `/api/admin/drip-stats`: HTTP 200; zero sent rows.
- `/api/admin/price-history`: HTTP 200; latest record is 2026-07-24 20:01 UTC.

## Recommended P0

Add a typed analytics helper and instrument `page_view`, `search_submit`, `compare_view`, `signup_complete`, `watchlist_add`, `onsale_view`, `newsletter_subscribe`, and `outbound_ticket_click`. Persist UTM/referrer data and publish a daily aggregate that can be reconciled to the admin API.
