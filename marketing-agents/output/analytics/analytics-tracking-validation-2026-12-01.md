## TicketScan Tracking Validation — 2026-12-01

### Result

GTM is present in live HTML across representative public and authenticated-route shells, but conversion telemetry is not implemented or cannot be verified from the repository.

### Checks

| Check | Result | Evidence |
|---|---|---|
| GTM container loads in source | PASS | Live HTML contains `GTM-T476F9S4` on `/`, `/register`, `/dashboard`, `/compare`, `/onsale`, `/venues` |
| Signup conversion event | FAIL / unverified | No `dataLayer.push` or equivalent event call found |
| Watchlist-add conversion event | FAIL / unverified | UI/API action exists; no analytics event call found |
| Price-comparison conversion event | FAIL / unverified | Comparison API exists; no analytics event call found |
| Newsletter conversion event | FAIL / unverified | Subscription API exists; no analytics event call found |
| UTM capture | FAIL / not found | No UTM persistence logic found in `web/src` or `index.js` |
| Admin activity feed | LIMITED | Only latest 20 rows, synthesized from users/watchlist/newsletter tables; no visitor or comparison events |

### Recommended follow-up

Add a single typed analytics helper that pushes signup, watchlist-add, newsletter-subscribe, comparison-run, and outbound-click events to `dataLayer`, then add a small QA check for required event names and UTM persistence. Connect a read-only daily export to the analytics agent so visitors, pageviews, sources, and bounce rate are reportable.

The requested `analytics-tracking` skill was unavailable, so this log records the direct live-site and source inspection fallback.
