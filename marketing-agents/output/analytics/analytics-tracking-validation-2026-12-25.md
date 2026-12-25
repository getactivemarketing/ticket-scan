## TicketScan Tracking Validation — 2026-12-25

### Scope

Fallback validation used because the requested `analytics-tracking` skill is not installed in this environment. Checked the deployed HTML and the local frontend source.

### Results

| Check | Result | Evidence |
|---|---|---|
| GTM loading | PASS on sampled pages | HTTP 200 and `GTM-T476F9S4` present on `/`, `/dashboard`, `/compare`, `/watchlist`, and `/venues` |
| Signup event | FAIL / not instrumented | No explicit `dataLayer.push`, `gtag`, or conversion event found; registration calls the API only |
| Watchlist-add event | FAIL / not instrumented | `EventCard` calls the watchlist API, but no analytics event is emitted |
| Price-comparison event | FAIL / not instrumented | Compare form calls the API, but no analytics event is emitted |
| Newsletter-subscribe event | FAIL / not instrumented | `NewsletterSignup` calls the API, but no analytics event is emitted |
| New-page GTM coverage | PASS by inheritance | GTM is injected in `web/src/app/layout.tsx`, the site-wide root layout |
| UTM capture | FAIL / not found | No `utm_*` handling found in `web/src` |

### Recommended repair

Add one shared, typed analytics helper that pushes the four conversion events and captures campaign parameters once per session. Configure matching GTM tags/triggers, then validate in GTM Preview and a production browser session. Do not use the current dashboard to report visitor, source, bounce, or conversion metrics until that feed exists.
