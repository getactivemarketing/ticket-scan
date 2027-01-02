# TicketScan Tracking Validation — 2027-01-02

**Result:** Partial pass. GTM container markup is present on sampled deployed routes. First-party conversion events, UTM attribution, and analytics reporting remain missing or unverified. The requested `analytics-tracking` skill is not installed in this environment; this is the fallback validation using deployed HTML, source inspection, and the live admin API.

## Live route spot-check

| Route | HTTP | GTM container |
|---|---:|---|
| `/` | 200 | `GTM-T476F9S4` present |
| `/dashboard` | 200 | `GTM-T476F9S4` present |
| `/compare` | 200 | `GTM-T476F9S4` present |
| `/register` | 200 | `GTM-T476F9S4` present |
| `/watchlist` | 200 | `GTM-T476F9S4` present |
| `/venues/madison-square-garden` | 404 | `GTM-T476F9S4` present in error document |

This confirms shared-layout markup only; it does not prove that tags inside GTM fire. GTM Preview/Tag Assistant access was unavailable.

## Required conversion events

| Event | Evidence | Status |
|---|---|:---:|
| Signup | `/api/auth/register` exists; no `dataLayer.push` or `gtag()` in `web/src` | **Missing** |
| Watchlist add | `/api/watchlist` exists; no durable conversion event found | **Missing** |
| Price comparison | `/api/events/compare` exists; no comparison event or activity record found | **Unavailable / missing** |
| Newsletter subscribe | `/api/newsletter/subscribe` exists; success path has no analytics event | **Missing** |

## Attribution and reporting

- No `dataLayer.push` calls or `gtag()` calls were found in `web/src`; only the GTM bootstrap and `@vercel/analytics/next` import are present.
- No `utm_` capture or persistence was found in `web/src`.
- No admin endpoint exposes unique visitors, pageviews, traffic sources, top pages, bounce rate, or email-attributed conversions.
- `/api/admin/activity` returns only 20 combined rows and cannot support reliable 7-day funnel analysis.
- `/api/admin/drip-stats` returned no sent-stat rows and 20 pending users.

## Immediate flags

1. Treat visitor, page, source, UTM, and conversion metrics as unavailable until a durable analytics reporting path exists.
2. Add typed events only after successful action completion for signup, watchlist add, newsletter subscription, onsale CTA, and outbound seller clicks.
3. Add first-touch/latest-touch UTM persistence without sending email addresses, auth tokens, target prices, raw API responses, or price-related fields to GTM.
4. Reconcile a controlled test cohort in GTM Preview/Tag Assistant before declaring events live.
5. Investigate the empty drip sent-stat table and pending users separately from analytics instrumentation.
