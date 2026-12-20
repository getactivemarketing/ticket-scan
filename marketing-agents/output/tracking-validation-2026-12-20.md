## TicketScan Tracking Validation — 2026-12-20

### Result

**Partial pass: GTM container loads; conversion instrumentation and attribution do not.**

The requested `analytics-tracking` skill was not present in the available skill catalog. This validation used the deployed HTML, the Next.js root layout, and a repository search as a fallback.

### Live route spot-check

The deployed homepage returned HTTP 200 and contained `GTM-T476F9S4`, `dataLayer`, and the `googletagmanager.com/gtm.js` bootstrap. The site-wide snippet is present in `web/src/app/layout.tsx`, so the container is expected on all routes rendered through the root layout. A browser/GTM Preview session was not available, so tag firing inside the container is not verified.

### Required conversion events

| Event | Frontend/API evidence | Status |
|---|---|:---:|
| Signup | `/api/auth/register` exists; no `dataLayer.push` or `gtag` event found | **Missing** |
| Watchlist add | `/api/watchlist` exists; no `dataLayer.push` or `gtag` event found | **Missing** |
| Price comparison | `/api/events/compare` exists; no comparison event or activity record found | **Missing** |
| Newsletter subscribe | `/api/newsletter/subscribe` exists; no `dataLayer.push` or `gtag` event found | **Missing** |

### Attribution and page analytics

- No `dataLayer.push` calls were found in `web/src`.
- No `gtag` calls were found in `web/src`.
- No `utm_` capture or persistence was found in `web/src`.
- `@vercel/analytics/next` is included in the root layout, but its event data is not available through the admin API used for this dashboard.
- No admin endpoint exposes unique visitors, traffic sources, top pages, pageviews, bounce rate, or email-attributed conversions.

### Recommended fixes

1. Add a small typed analytics helper that pushes `signup`, `watchlist_add`, `comparison_run`, and `newsletter_subscribe` after successful API responses.
2. Capture first-touch and latest-touch UTM parameters in session/local storage and send them with conversion events.
3. Add a server-side daily aggregation endpoint or reporting export for visitors, sources, pages, and conversions.
4. Add a GTM Preview check to deployment QA; the HTML check confirms only that the container loads, not that tags fire.

