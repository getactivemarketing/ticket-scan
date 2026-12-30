# TicketScan Tracking Validation — 2026-12-30

The requested `analytics-tracking` skill is not installed in this workspace. This is a manual fallback using the deployed HTML and local frontend source.

| Check | Result | Evidence |
|---|---|---|
| GTM loading | PASS | All seven sampled production routes returned HTTP 200 and included `GTM-T476F9S4`. |
| Signup event | FAIL / not instrumented | Registration calls the auth API; no explicit `dataLayer.push`, `gtag`, or named signup event was found. |
| Watchlist-add event | FAIL / not instrumented | `EventCard` calls `api.addToWatchlist`; no analytics event is emitted. |
| Price-comparison event | FAIL / not instrumented | Compare flow calls the API; no observable comparison event is emitted. |
| Newsletter-subscribe event | FAIL / not instrumented | `NewsletterSignup` posts to `/api/newsletter/subscribe`; no analytics event is emitted. |
| GTM coverage on new pages | PASS by inheritance | GTM is injected in the site-wide root layout, `web/src/app/layout.tsx`. |
| UTM capture | FAIL / not found | No `utm_*` parsing or persistence was found in `web/src`; the admin API exposes no attribution fields. |
| Pageview/top-page reporting | FAIL / unavailable | No pageview or bounce-rate report is exposed by the admin API. Vercel Analytics is present in the root layout, but no export was available to this run. |

## Recommended repair

Add one shared typed analytics helper that pushes the four conversion events plus `search_started`, `event_opened`, `seller_click`, and `onsale_opened`. Capture campaign parameters once per session where consent permits, configure matching GTM triggers/tags, and validate in GTM Preview plus a production browser session before using these metrics for optimization.
