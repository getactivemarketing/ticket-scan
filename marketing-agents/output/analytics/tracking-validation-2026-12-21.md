## Tracking Validation Log — 2026-12-21

### Result: PARTIAL / NEEDS INSTRUMENTATION

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage | PASS | Live `https://www.ticketscan.io/` returned HTTP 200 and includes GTM container `GTM-T476F9S4`, the `dataLayer` bootstrap, and the noscript iframe. |
| GTM implementation in app shell | PASS | `web/src/app/layout.tsx` includes the GTM script and noscript iframe. |
| Signup conversion event | NOT VERIFIED | Registration calls the auth API, but no explicit `dataLayer.push` or named analytics event was found in the registration/auth source. Backend activity does record signup events. |
| Watchlist-add conversion event | NOT VERIFIED | Backend activity records watchlist additions, but no explicit client-side analytics event was found. |
| Price-comparison conversion event | NOT VERIFIED | No named event was found, and the admin activity feed has no comparison event type. |
| Newsletter-subscribe conversion event | NOT VERIFIED | The form posts to the newsletter API, but no explicit client-side analytics event was found. |
| GTM on all routes | NOT VERIFIED | Root layout indicates broad coverage, but only the homepage was live spot-checked. |
| New pages missing tracking | NOT VERIFIED | No route-by-route browser crawl or GA/GTM export is available in this environment. |
| UTM capture | NOT VERIFIED | No GA4 export, request log, or UTM persistence path was exposed by the checked admin endpoints. |

### Confirmed backend activity

- Last recent activity feed: 1 watchlist addition on Dec. 21, 10 activity records on or after Dec. 18, and no newsletter or signup activity on Dec. 21.
- The backend records `signup`, `watchlist`, and `newsletter` activity types, but this is not proof that GTM conversion events fire.

### Recommended instrumentation follow-up

1. Add a single typed client helper for `dataLayer.push` events.
2. Emit `signup`, `watchlist_add`, `price_comparison`, and `newsletter_subscribe` only after successful API responses.
3. Include `event_id`, `source`, and a privacy-safe route/context field; do not send email addresses to analytics.
4. Add a testable GTM/GA4 debug checklist and expose a read-only analytics export for this daily job.

### Tooling note

The requested `analytics-tracking` skill is not installed in this Codex environment. This log is therefore based on live HTML inspection and repository static inspection, not a browser debugger session.
