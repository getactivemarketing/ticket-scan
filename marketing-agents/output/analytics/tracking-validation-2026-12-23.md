## Tracking Validation Log — 2026-12-23

Requested skill: `analytics-tracking`. Status: **unavailable in this session**. Validation was performed with direct source inspection and live HTTP checks.

### Live route checks

All tested routes returned HTTP 200 and included GTM container `GTM-T476F9S4`:

- `/`
- `/dashboard`
- `/compare`
- `/watchlist`
- `/register`
- `/login`
- `/venues/metlife-stadium`

`/signup` returned **HTTP 404**. The working registration route is `/register`.

### Event checks

| Event | Result | Evidence |
|---|---|---|
| Signup | FAIL / not instrumented | No `dataLayer.push` in deployed HTML or `web/src`; `/register` is live, `/signup` is 404 |
| Watchlist add | FAIL / not instrumented | No `dataLayer.push` in deployed HTML or `web/src` |
| Price comparison | FAIL / not instrumented | No `dataLayer.push` in deployed HTML or `web/src` |
| Newsletter subscribe | FAIL / not instrumented | No `dataLayer.push` in deployed HTML or `web/src` |
| GTM loading | PASS at markup level | GTM script and noscript iframe present on all seven tested routes |
| UTM capture | NOT VERIFIABLE | No analytics export or event payload inspection is available to this agent |

### Source inspection

The frontend layout initializes GTM in `web/src/app/layout.tsx`, but repository search found no conversion-event pushes. The presence of the container is therefore not evidence that funnel events are recorded.

### Action required

Instrument the four requested conversion events plus outbound seller clicks, then verify each event in GTM Preview and a production browser session. Add a route redirect from `/signup` to `/register` before sending traffic to registration CTAs.
