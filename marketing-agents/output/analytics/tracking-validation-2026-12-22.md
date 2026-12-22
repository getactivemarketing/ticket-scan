## Tracking Validation Log — 2026-12-22

### Result: PARTIAL / NEEDS INSTRUMENTATION

| Check | Result | Evidence |
|---|---|---|
| GTM loads on homepage | PASS | Live homepage returned HTTP 200 and includes GTM container `GTM-T476F9S4`, the `dataLayer` bootstrap, and the noscript iframe. |
| GTM implementation in app shell | PASS | `web/src/app/layout.tsx` contains the GTM script and noscript iframe. |
| GTM on representative routes | PASS | Live `/`, `/dashboard`, `/compare`, `/venues/metlife-stadium`, and `/onsales` responses all contained `GTM-T476F9S4`. This is a spot check, not a full route crawl. |
| Signup conversion event | NOT VERIFIED | `AuthContext.register` calls the auth API and updates auth state, but no named `dataLayer.push` or `gtag()` event exists in the frontend source. Backend activity records signup events, which is not proof that GTM receives a conversion event. |
| Watchlist-add conversion event | NOT VERIFIED | `EventCard` calls `api.addToWatchlist`, but no named analytics event exists in the frontend source. |
| Price-comparison conversion event | NOT VERIFIED | `compare/page.tsx` calls `api.compareEvents`, but no named analytics event exists and the admin activity feed has no comparison event type. |
| Newsletter-subscribe conversion event | NOT VERIFIED | `NewsletterSignup` posts to `/api/newsletter/subscribe`, but no named analytics event exists after a successful response. |
| New pages missing tracking | NOT VERIFIED | Root layout suggests broad coverage, but no browser debugger or route-by-route crawl is available. |
| UTM capture | NOT VERIFIED | No UTM persistence path or GA4 export is exposed by the checked admin endpoints. |

### Confirmed backend activity

- The current activity feed shows two signups and three watchlist additions from 2026-12-15 through 2026-12-21.
- No newsletter activity is visible in that period.
- No comparison-run event is exposed.
- No price-alert events have fired; price tracking is known to be down and must not be presented as healthy.

### Recommended instrumentation follow-up

1. Add one typed client helper for `dataLayer.push` events.
2. Emit `signup`, `watchlist_add`, `price_comparison`, and `newsletter_subscribe` only after successful API responses.
3. Include event context such as `event_id`, route, and source; never send email addresses to analytics.
4. Persist approved UTM fields in a first-party session or attribution record.
5. Add a read-only analytics export or GA4 Data API feed for this daily job.

### Tooling note

The requested `analytics-tracking` skill is not installed in this Codex environment. This log uses live HTML spot checks and static repository inspection, not a browser debugger session.

