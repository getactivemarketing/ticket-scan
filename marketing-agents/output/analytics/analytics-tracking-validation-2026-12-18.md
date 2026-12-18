## TicketScan Tracking Validation — 2026-12-18

### Result

**Partial pass: the GTM container loads on sampled live routes; first-party conversion telemetry and attribution remain missing or unverified.** The requested `analytics-tracking` skill is not installed in this workspace, so this validation used live HTML checks plus repository/source inspection.

### Live route spot-check

| Route | HTTP | GTM container |
|---|---:|:---:|
| `/` | 200 | Present (`GTM-T476F9S4`) |
| `/dashboard` | 200 | Present |
| `/compare` | 200 | Present |
| `/register` | 200 | Present |
| `/watchlist` | 200 | Present |
| `/venues/metlife-stadium` | 200 | Present |

This confirms the container snippet is in the route shells. It does not prove that tags inside the container fire correctly; no GTM Preview/Tag Assistant session or container export was available.

### Required conversion events

| Event | Status | Evidence |
|---|:---:|---|
| Signup | **Missing / unverified** | Registration API exists, but no `dataLayer.push` or `gtag` event was found in frontend source. |
| Watchlist add | **Missing / unverified** | Watchlist API/UI exists, but no conversion event was found. |
| Price comparison | **Missing / unverified** | Comparison API exists, but no comparison event or admin aggregate was found. |
| Newsletter subscribe | **Missing / unverified** | Newsletter API exists, but no conversion event was found. |

### Attribution and reporting

- No UTM capture or persistence was found in the frontend source.
- The admin API exposes users, watchlist rows, newsletter rows, alerts, activity, and popular events, but not unique visitors, page views, bounce rate, traffic sources, or comparison totals.
- The activity endpoint currently shows only the latest 20 synthesized user/watchlist/newsletter records, so it is not a complete analytics event stream.
- `/api/admin/drip-stats` returns an empty sent-statistics array; delivery cannot be validated from this endpoint.

### Immediate follow-up

1. Add a typed analytics helper that pushes conversion events only after successful API responses.
2. Capture first-touch and latest-touch UTM parameters without sending email addresses, tokens, target prices, or raw API responses to GTM.
3. Add a read-only daily aggregate for visitors, page views, comparisons, conversions, outbound clicks, and UTM dimensions.
4. Validate the event contract in GTM Preview/Tag Assistant and reconcile a controlled test cohort against backend rows.

