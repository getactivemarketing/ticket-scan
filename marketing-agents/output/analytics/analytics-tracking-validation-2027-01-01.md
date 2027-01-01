## Analytics Tracking Validation — 2027-01-01

Requested skill: `analytics-tracking` was not installed in the workspace. Validation used source inspection plus live route checks.

### Results

| Check | Result | Evidence |
|---|---|---|
| GTM loading | PASS (presence only) | `web/src/app/layout.tsx` embeds GTM container `GTM-T476F9S4`; deployed homepage contains the same container reference. Runtime tag firing was not observable without GTM/GA access. |
| Site-wide placement | PASS (implementation) | GTM script and noscript iframe are in the root layout. |
| Homepage | PASS | `https://www.ticketscan.io/` returned HTTP 200. |
| Dashboard | PASS | `/dashboard` returned HTTP 200. |
| Compare | PASS | `/compare` returned HTTP 200. |
| Register | PASS | `/register` returned HTTP 200. |
| Watchlist | PASS | `/watchlist` returned HTTP 200. |
| Signup event | NOT VERIFIED / GAP | No explicit `dataLayer.push`, `gtag`, or analytics event call found around registration. Server-side signup activity exists in the admin API, but that does not prove a browser conversion event fired. |
| Watchlist-add event | NOT VERIFIED / GAP | `EventCard.tsx` calls the watchlist API but does not emit an analytics event. |
| Price-comparison event | NOT VERIFIED / GAP | Compare API/page exists, but no explicit client analytics event was found. |
| Newsletter event | NOT VERIFIED / GAP | `NewsletterSignup.tsx` calls the subscribe API but does not emit an analytics event. |
| UTM capture | NOT VERIFIED / GAP | No analytics export or explicit UTM persistence was available to inspect. |

### Recommended follow-up

Add one shared client event helper and emit named events after confirmed success: `signup_complete`, `watchlist_add`, `comparison_run`, and `newsletter_subscribe`. Then validate each event in GTM Preview/GA4 DebugView and expose a read-only analytics export to the daily agent. No code changes were made during this reporting run.
