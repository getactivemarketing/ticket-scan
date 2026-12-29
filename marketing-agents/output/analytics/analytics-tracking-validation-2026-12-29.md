# Analytics Tracking Validation — 2026-12-29

## Result

**GTM container loading: PASS. Application conversion instrumentation: FAIL / absent.**

The requested `analytics-tracking` skill is not installed in this workspace. This is a manual equivalent using repository inspection and live HTML checks.

## Live Route Spot Check

All sampled routes returned HTTP 200 and contained `GTM-T476F9S4` plus the Google Tag Manager script reference:

`/`, `/dashboard`, `/compare`, `/register`, `/watchlist`, `/onsales`, `/venues/metlife-stadium`

The only data-layer event observed in the rendered HTML was the container bootstrap event, `gtm.js`.

## Event Matrix

| Event | UI/API action exists | Analytics event found | Status |
|---|---|---|---|
| Signup completed | Yes: `AuthContext.register` → `/api/auth/register` | No | FAIL |
| Watchlist added | Yes: `EventCard` → `api.addToWatchlist` | No | FAIL |
| Price comparison started | Yes: compare page → `api.compareEvents` | No | FAIL |
| Newsletter subscribed | Yes: `NewsletterSignup` → `/api/newsletter/subscribe` | No | FAIL |
| Seller/outbound click | Yes: external seller links | No | FAIL |
| Search started | Search UI exists | No | FAIL |
| Venue guide opened | Route exists | No | FAIL |
| Onsale calendar opened | Route exists | No | FAIL |

## UTM Validation

No `utm_source`, `utm_medium`, `utm_campaign`, `URLSearchParams` persistence, or equivalent attribution code was found in the frontend source. The admin API exposes no traffic-source report. **UTM capture cannot be verified and should be treated as absent.**

## Recommended Engineering Follow-up

Add one shared analytics helper that pushes named events to `window.dataLayer`, then instrument the event matrix above. Include route family, event/category identifiers where safe, and UTM source/medium/campaign on first landing. Verify in GTM Preview and with a browser session before using the data for campaign optimization.
