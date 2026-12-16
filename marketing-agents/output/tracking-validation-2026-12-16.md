## TicketScan Tracking Validation — 2026-12-16

### Result

**Partial pass: GTM container loads; conversion instrumentation and attribution do not.**

### Live route spot-check

The following deployed routes returned HTTP 200 and contained the GTM container `GTM-T476F9S4` plus the standard `dataLayer`/`gtm.js` bootstrap:

| Route | HTTP | GTM bootstrap |
|---|---:|:---:|
| `/` | 200 | Present |
| `/dashboard` | 200 | Present |
| `/compare` | 200 | Present |
| `/register` | 200 | Present |
| `/watchlist` | 200 | Present |
| `/venues/metlife-stadium` | 200 | Present |

This verifies the container snippet is included site-wide through the root layout. It does not verify that tags inside the GTM container are configured correctly, because no GTM preview/debug session or container export is available.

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
- The `@vercel/analytics/next` component is included in the root layout, but its event data is not available through the admin API used for this dashboard.
- No admin endpoint exposes unique visitors, traffic sources, top pages, pageviews, bounce rate, or email-attributed conversions.

### Recommended fixes

1. Add a small typed analytics helper that pushes `signup`, `watchlist_add`, `comparison_run`, and `newsletter_subscribe` events to `window.dataLayer` after successful API responses.
2. Capture first-touch and latest-touch UTM parameters in session/local storage and send them with conversion events.
3. Add a server-side daily aggregation endpoint or connect a reporting export so the daily agent can query visitors, sources, pages, and conversions.
4. Add a GTM preview check to deployment QA; the HTML check confirms only that the container loads, not that tags fire.
