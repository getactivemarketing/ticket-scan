## TicketScan Tracking Validation — 2026-12-13

**Method:** Direct live HTML spot-check of deployed routes plus repository inspection. The requested `analytics-tracking` skill is not installed in this environment.

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage `/` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| GTM loads on `/register` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| GTM loads on `/dashboard` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| GTM loads on `/compare` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| GTM loads on `/venues` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| GTM loads on `/watchlist` | PASS | HTTP 200; live HTML contains `GTM-T476F9S4` |
| `/onsale` page availability | FAIL | HTTP 404; the error page contains the shared GTM snippet, but the route is unavailable |
| Signup conversion event | FAIL / unverified | No explicit `dataLayer.push`, `window.dataLayer`, or `gtag()` call found in `web/src` |
| Watchlist-add conversion event | FAIL / unverified | Watchlist action exists, but no explicit analytics event found |
| Price-comparison conversion event | FAIL / unverified | No explicit analytics event found; current price tracking is unavailable |
| Newsletter-subscribe event | FAIL / unverified | Newsletter action exists, but no explicit analytics event found |
| UTM capture/persistence | FAIL / not found | No `utm_` capture or persistence implementation found in `web/src` |
| New-page coverage | PARTIAL | Shared layout injects GTM on available pages; `/onsale` is currently a 404 and conversion instrumentation is absent |

### Immediate flags

1. Restore the deployed `/onsale` route or remove it from campaign links until it returns 200.
2. Add a small typed analytics helper that pushes signup, watchlist-add, price-comparison, and newsletter-subscribe events to `window.dataLayer`.
3. Persist `utm_source`, `utm_medium`, `utm_campaign`, and related parameters at landing time, then expose daily aggregates in the admin API.
4. Run GTM Preview/Tag Assistant QA after event implementation; source presence alone does not prove tags fire.
5. Add admin reporting for unique visitors, pageviews, bounce rate, conversions, and UTM dimensions.
