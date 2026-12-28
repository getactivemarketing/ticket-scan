# Tracking Validation Log — 2026-12-28

Requested skill: `analytics-tracking`. Status: **unavailable in this session**. Validation used live HTTP checks and repository static inspection.

## Live route checks

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage | PASS | HTTP 200; live HTML includes `GTM-T476F9S4`, `dataLayer`, and `googletagmanager`. |
| GTM loads on dashboard | PASS | HTTP 200; same GTM container and loader present. |
| GTM loads on onsales | PASS | HTTP 200; same GTM container and loader present. |
| GTM on all routes | NOT VERIFIED | Three representative routes passed; no full route crawl or browser debugger session is available. |

## Conversion event checks

| Event | Result | Evidence |
|---|---|---|
| Signup | FAIL / not instrumented | No named `dataLayer.push` or `gtag()` conversion call found in frontend source. |
| Watchlist add | FAIL / not instrumented | Watchlist API call exists, but no analytics event call was found around the successful action. |
| Price comparison | FAIL / not instrumented | Compare API call exists, but no named analytics event or admin activity type was found. |
| Newsletter subscribe | FAIL / not instrumented | Newsletter API call exists, but no analytics event follows successful subscription. |
| UTM capture | NOT VERIFIABLE | No UTM persistence path or analytics export is exposed to this task. |

## Production API spot-check

- All nine requested admin endpoints returned HTTP 200.
- `/api/admin/stats`: 284 users, 265 watchlist items, 8 active subscribers, 0 active alerts, 0 triggered alerts.
- `/api/admin/alerts`: successful response with zero rows; this does not prove alert functionality is healthy because price tracking is down.
- `/api/admin/drip-stats`: zero sent-stat rows and 20 pending users.
- `/api/admin/price-history`: 50 rows returned; newest `checked_at` is 2026-07-24.

## Recommended repair order

1. Add one typed client helper for `dataLayer.push` events.
2. Emit `signup`, `watchlist_add`, `price_comparison`, and `newsletter_subscribe` only after successful API responses; never send email addresses.
3. Persist approved first-touch and latest-touch UTM fields with consent-aware storage.
4. Verify each event in GTM Preview and GA4 DebugView, then repeat the route smoke check.
