## TicketScan Tracking Validation — 2026-12-04

### Result

**GTM container load: PASS. Custom conversion tracking: FAIL / not implemented.**

### Checks

| Check | Result | Evidence |
|---|---|---|
| GTM on homepage | PASS | `GTM-T476F9S4` present in live HTML |
| GTM on dashboard | PASS | `GTM-T476F9S4` present in live HTML |
| GTM on watchlist | PASS | `GTM-T476F9S4` present in live HTML |
| Signup event | FAIL | No custom `dataLayer.push`; backend activity has signup rows |
| Watchlist-add event | FAIL | No custom `dataLayer.push`; backend activity has watchlist rows |
| Price-comparison event | FAIL / unavailable | No custom event; price-comparison feature is currently down |
| Newsletter-subscribe event | FAIL | No custom `dataLayer.push`; backend has 8 subscribers |
| UTM capture/reporting | NOT VERIFIABLE | No source-attribution endpoint or report available |

### Recommended fix

Add a single typed analytics helper around `window.dataLayer.push` and call it after confirmed success for signup, watchlist add, newsletter subscribe, and outbound ticket clicks. Validate in GTM Preview before using funnel or channel numbers in marketing reports.
