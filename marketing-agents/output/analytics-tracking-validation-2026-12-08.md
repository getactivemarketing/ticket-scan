## TicketScan Tracking Validation — 2026-12-08

### Result

**FAIL / incomplete.** The GTM container is present on sampled live pages, but conversion-event delivery and UTM capture are not verifiable. The requested `analytics-tracking` skill is not installed in this session; checks were performed directly against live HTML and frontend source.

| Check | Result | Evidence / limitation |
|---|---|---|
| GTM loads on homepage | PASS | Live HTML contains `GTM-T476F9S4`, `dataLayer`, and the GTM loader. |
| GTM loads on dashboard | PASS | Live HTML contains the same container and loader. |
| GTM loads on venue page | PASS | Live HTML contains the same container and loader. |
| Signup event fires | FAIL / unverified | No explicit `dataLayer.push` or `gtag` conversion wiring found in `web/src`. Interactive GTM Preview was not available. |
| Watchlist-add event fires | FAIL / unverified | `EventCard.tsx` calls the API, but no explicit analytics event wiring was found. |
| Price-comparison event fires | FAIL / unverified | `compare/page.tsx` calls the compare API, but no explicit analytics event wiring was found. |
| Newsletter-subscribe event fires | FAIL / unverified | `NewsletterSignup.tsx` posts to the API, but no explicit analytics event wiring was found. |
| UTM parameters captured | FAIL / not found | No `utm_` persistence or attribution implementation was found in the inspected frontend source. |
| Admin analytics endpoints | FAIL | All nine requested endpoints returned HTTP 401 with the documented key. |

### Recommended follow-up

1. Reconcile the Railway `ADMIN_SECRET` with the local marketing `ADMIN_KEY` and rerun the daily pull.
2. Add typed post-success `dataLayer.push` events for signup, watchlist add, comparison, and newsletter subscribe.
3. Define and persist first-touch and last-touch UTM fields, then expose them in a queryable report.
4. Run an interactive GTM Preview smoke test for all four conversion paths.

