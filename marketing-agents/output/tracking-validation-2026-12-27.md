## TicketScan Tracking Validation — 2026-12-27

### Result

**Partial pass.** The GTM bootstrap is present on sampled deployed routes. Required first-party conversion events and UTM attribution remain missing or unverified. The requested `analytics-tracking` skill is not installed in this session; this log uses deployed HTML, source inspection, and the live admin API as the fallback.

### Live route spot-check

| Route | HTTP | GTM container |
|---|---:|---|
| `/` | 200 | `GTM-T476F9S4` present |
| `/dashboard` | 200 | `GTM-T476F9S4` present |
| `/compare` | 200 | `GTM-T476F9S4` present |
| `/venues/madison-square-garden` | 404 | `GTM-T476F9S4` present in the error document |

The shared root layout injects the GTM bootstrap and noscript iframe. This confirms container markup, not that tags inside the container fire; GTM Preview/Tag Assistant access was not available.

### Required conversion events

| Event | Evidence | Status |
|---|---|:---:|
| Signup | `/api/auth/register` exists; no `dataLayer.push` or `gtag()` found in `web/src` | **Missing** |
| Watchlist add | `/api/watchlist` exists; no durable conversion event found | **Missing** |
| Price comparison | `/api/events/compare` exists; no comparison event or activity record found | **Unavailable / missing** |
| Newsletter subscribe | `/api/newsletter/subscribe` exists; form handles success but does not push an analytics event | **Missing** |

### Attribution and reporting

- No `dataLayer.push` calls were found in `web/src` beyond the GTM bootstrap’s standard `gtm.js` initialization.
- No `gtag()` calls were found in `web/src`.
- No `utm_` capture or persistence was found in `web/src`.
- `@vercel/analytics/next` is present in the root layout, but its event data is not available through the admin endpoints used by this dashboard.
- No admin endpoint exposes unique visitors, pageviews, traffic sources, top pages, bounce rate, or email-attributed conversions.
- The admin activity endpoint currently exposes only 20 rows and does not provide enough history for a reliable weekly funnel report.

### Immediate flags

1. Treat visitor, page, source, UTM, and conversion metrics as unavailable until a durable analytics reporting path exists.
2. Add typed event pushes only after successful action completion for signup, watchlist add, newsletter subscription, onsale CTA, and outbound seller clicks.
3. Add first-touch/latest-touch UTM persistence without sending email addresses, auth tokens, target prices, or raw API responses to GTM.
4. Reconcile a controlled test cohort in GTM Preview/Tag Assistant before declaring events live.
5. Investigate the empty drip sent-stat table and 20 pending users separately from analytics instrumentation.
