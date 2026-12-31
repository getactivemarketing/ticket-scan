# TicketScan Tracking Validation — 2026-12-31

## Result

**Partial pass: GTM is present on sampled live routes; first-party conversion telemetry and attribution remain missing or unverified.** The requested `analytics-tracking` skill is not installed in this workspace, so this validation used live HTML checks, frontend source inspection, and admin endpoint responses.

## Live route spot-check

| Route | HTTP | GTM container |
|---|---:|---:|
| `/` | 200 | Present (`GTM-T476F9S4`) |
| `/dashboard` | 200 | Present |
| `/compare` | 200 | Present |
| `/register` | 200 | Present |
| `/watchlist` | 200 | Present |
| `/venues/metlife-stadium` | 200 | Present |

This confirms the container snippet is in the route shells. It does not prove that tags inside the container fire; no GTM Preview/Tag Assistant session or container export was available.

## Required conversion events

| Event | Status | Evidence |
|---|:---:|---|
| Signup | **Missing / unverified** | Registration API and backend row exist, but no first-party conversion push was found in frontend source. |
| Watchlist add | **Missing / unverified** | Watchlist API/UI exists, but no conversion event was found. |
| Price comparison | **Missing / unverified** | Comparison API exists, but no comparison event or admin aggregate was found. |
| Newsletter subscribe | **Missing / unverified** | Newsletter API exists, but no conversion event was found. |

The live HTML contains the GTM bootstrap `dataLayer` initialization (`gtm.js`); that is not evidence that the four business events are pushed.

## Attribution and reporting

- No UTM capture or persistence was found in the frontend source.
- The admin API exposes users, watchlist rows, newsletter rows, alerts, activity, and popular events, but not unique visitors, page views, bounce rate, traffic sources, or comparison totals.
- The activity endpoint is a latest-20 synthesized view, not a complete analytics event stream.
- `/api/admin/drip-stats` returned an empty sent-statistics array; delivery cannot be validated from this endpoint.

## Immediate follow-up

1. Add a typed analytics helper that pushes conversion events only after successful API responses.
2. Capture first-touch and latest-touch UTM parameters without sending email addresses, tokens, target prices, or raw API responses to GTM.
3. Add a read-only daily aggregate for visitors, page views, comparisons, conversions, outbound clicks, and UTM dimensions.
4. Validate the event contract in GTM Preview/Tag Assistant and reconcile a controlled test cohort against backend rows.

