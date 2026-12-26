## TicketScan Tracking Validation — 2026-12-26

### Scope

Fallback validation used because the requested `analytics-tracking` skill is not installed in this environment. Checked six deployed routes and the local frontend source.

| Check | Result | Evidence |
|---|---|---|
| GTM loading | PASS on sampled pages | HTTP 200 and `GTM-T476F9S4` present on `/`, `/dashboard`, `/compare`, `/watchlist`, `/venues`, and `/register` |
| Signup event | FAIL / not instrumented | Registration calls the API, but no explicit `dataLayer.push`, `gtag`, or conversion event was found |
| Watchlist-add event | FAIL / not instrumented | `EventCard` calls the watchlist API, but emits no analytics event |
| Price-comparison event | FAIL / not instrumented | Compare form calls the API, but emits no analytics event; price-derived reporting remains disabled |
| Newsletter-subscribe event | FAIL / not instrumented | `NewsletterSignup` calls the API, but emits no analytics event |
| New-page GTM coverage | PASS by inheritance | GTM is injected in `web/src/app/layout.tsx`, the site-wide root layout |
| UTM capture | FAIL / not found | No `utm_*` handling found in `web/src` |

### Immediate Issues

- There is no connected visitor/page-view reporting feed for this agent, so top pages, bounce rate, traffic sources, and conversion rates are unavailable.
- The admin activity endpoint exposes only 20 recent records and has no visible pagination, limiting reliable trend analysis.
- Drip stats expose pending users and schedule data but no sent/failure reconciliation for this window.

### Recommended Repair

Add one shared typed analytics helper that pushes conversion events only after successful action completion and captures first-touch/latest-touch UTM parameters without sensitive data. Configure matching GTM triggers, then validate in GTM Preview and a production browser session. Add a read-only aggregate endpoint with durable event storage before reporting funnel metrics.
