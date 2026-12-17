# Tracking Validation Log — 2026-12-17

## Scope

Checked the deployed site at `https://www.ticketscan.io/`, `/dashboard`, and `/venues/metlife-stadium`; queried all supplied admin endpoints with the configured admin header; searched the frontend source for GTM and custom event instrumentation.

## Results

| Check | Result | Evidence |
|---|---|---|
| GTM loading | PASS on sampled pages | Live HTML contains `GTM-T476F9S4`, `dataLayer`, and `googletagmanager` on all three sampled routes; HTTP 200. |
| Signup event | FAIL / unverified | No custom `dataLayer` or `gtag` event implementation found; admin activity shows signup records but does not prove analytics conversion firing. |
| Watchlist-add event | FAIL / unverified | No custom event implementation found; API activity is operational only. |
| Price-comparison event | FAIL / unverified | No custom event implementation found; no analytics export available. |
| Newsletter-subscribe event | FAIL / unverified | No custom event implementation found; subscriber totals exist in admin but attribution is unavailable. |
| New-page coverage | PARTIAL | GTM appears in sampled homepage, dashboard, and venue page HTML. Full route crawl and browser interaction test were not possible from the available tooling. |
| UTM capture | UNVERIFIED | No analytics reporting/export or source-attributed event data exposed by the checked admin endpoints; no implementation evidence found in the source scan. |

## Admin API health

- `/api/admin/stats`: HTTP 200; 282 users, 262 watchlist items, 8 active subscribers, 0 active/triggered alerts.
- `/api/admin/users`: HTTP 200; 282 total users.
- `/api/admin/watchlist`: HTTP 200.
- `/api/admin/newsletter`: HTTP 200; 8 subscribers.
- `/api/admin/alerts`: HTTP 200; 0 alerts.
- `/api/admin/activity`: HTTP 200; latest returned activity is 2026-12-10.
- `/api/admin/popular-events`: HTTP 200.
- `/api/admin/drip-stats`: HTTP 200; empty stats array and 20 pending users.
- `/api/admin/price-history`: HTTP 200; 50 returned records, latest 2026-07-24.

## Recommended fix priority

1. Add one shared analytics helper that pushes named events for signup, watchlist add, comparison submit, newsletter subscribe, and outbound ticket clicks, including page path and UTM fields.
2. Verify the events in GTM Preview/GA4 DebugView across homepage, dashboard, event, watchlist, and newsletter flows.
3. Investigate why the drip cron reports pending users but no sent-email stats.
4. Add a daily export or API-backed time series for visitors, page views, bounce rate, source/medium, and event conversions so the dashboard can calculate real 24-hour and 7-day comparisons.
