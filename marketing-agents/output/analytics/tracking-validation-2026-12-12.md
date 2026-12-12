## TicketScan Tracking Validation — 2026-12-12

**Method:** Direct live HTML spot-check of deployed routes plus repository inspection. The requested `analytics-tracking` skill is not installed in this environment.

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on register | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on dashboard | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on compare | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on onsale | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on venues | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| GTM loads on watchlist | PASS | HTTP response succeeded; live HTML contains `GTM-T476F9S4` |
| Signup conversion event | FAIL / unverified | No explicit `dataLayer.push`, `window.dataLayer`, or `gtag()` call found in `web/src` |
| Watchlist-add conversion event | FAIL / unverified | Watchlist action exists, but no explicit analytics event was found |
| Price-comparison conversion event | FAIL / unverified | No explicit analytics event was found; current price tracking is unavailable |
| Newsletter-subscribe event | FAIL / unverified | Newsletter action exists, but no explicit analytics event was found |
| UTM capture/persistence | FAIL / not found | No `utm_` capture or persistence implementation found in `web/src` |
| New-page coverage | PASS for container / PARTIAL for events | GTM is injected from shared `web/src/app/layout.tsx`; event instrumentation is absent |

### Immediate flags

1. Add a small typed analytics helper that pushes signup, watchlist-add, price-comparison, and newsletter-subscribe events to `window.dataLayer`.
2. Persist `utm_source`, `utm_medium`, `utm_campaign`, and related parameters at landing time, then expose daily aggregates in the admin API.
3. Run GTM Preview/Tag Assistant QA after event implementation; source presence alone does not prove tags fire.
4. Add admin reporting for unique visitors, pageviews, bounce rate, conversions, and UTM dimensions.
