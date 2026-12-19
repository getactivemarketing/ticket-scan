# Tracking Validation Log — 2026-12-19

## Results

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage | PASS | Live HTML includes container `GTM-T476F9S4`, `dataLayer`, and `googletagmanager.com/gtm.js`. |
| GTM loads on dashboard | PASS | Same container and loader present in live HTML. |
| GTM loads on compare page | PASS | Same container and loader present in live HTML. |
| GTM loads on venue page | PASS | Same container and loader present in live HTML. |
| Signup conversion event | FAIL | No `dataLayer.push` or equivalent conversion call in frontend source. Production activity confirms signups exist, but not analytics events. |
| Watchlist-add conversion event | FAIL | No analytics event call found around watchlist creation. |
| Price-comparison conversion event | FAIL | No analytics event call found around the compare flow. The feature is also affected by the current price-data outage. |
| Newsletter-subscribe conversion event | FAIL | Newsletter API call exists, but no analytics event call follows it. |
| UTM capture | FAIL / UNVERIFIED | No UTM parsing or persistence code found in `web/src`. |
| New pages missing GTM | NOT OBSERVED | Spot-check passed on four representative live routes; a full crawl was not run. |

## Production API spot-check

- `/api/admin/stats`: 284 users, 264 watchlist items, 8 active subscribers, 0 triggered alerts.
- `/api/admin/alerts`: successful response with zero rows; this does not establish that alert functionality is healthy because price tracking is currently down.
- `/api/admin/drip-stats`: successful response, but zero sent-stat rows.
- `/api/admin/price-history`: 50 rows returned; newest `checked_at` is 2026-07-24.

## Recommended repair order

1. Add one shared client-side analytics helper that pushes named events with a stable schema.
2. Instrument `signup`, `watchlist_add`, `newsletter_subscribe`, `event_compare`, and outbound seller clicks.
3. Persist first-touch and latest-touch UTM values with consent-aware storage.
4. Verify each event in GTM Preview and GA4 DebugView, then repeat the four-route smoke check.
