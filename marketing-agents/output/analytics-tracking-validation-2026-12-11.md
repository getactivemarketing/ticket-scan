## TicketScan Tracking Validation — 2026-12-11

The requested `analytics-tracking` skill is not installed in this workspace. This is a direct deployed-site and source inspection, not a browser-based GTM Preview validation.

### Results

| Check | Result | Evidence / limitation |
|---|---|---|
| GTM loads on homepage | PASS | Live HTML contains `GTM-T476F9S4`, `dataLayer`, the GTM loader, and the noscript iframe. |
| GTM loads on dashboard | PASS | Live HTML contains the same container and loader. |
| GTM loads on venue page | PASS | Live HTML contains the same container and loader. |
| GTM loads on newsletter page | PASS | Live HTML contains the same container and loader. |
| Signup event fires | UNVERIFIED | A non-interactive HTTP check cannot observe event delivery; no explicit conversion push was found in the inspected frontend source. |
| Watchlist-add event fires | UNVERIFIED | No observable event delivery evidence was available from the admin API or inspected frontend source. |
| Price-comparison event fires | UNVERIFIED | No observable event delivery evidence was available from the admin API or inspected frontend source. |
| Newsletter-subscribe event fires | UNVERIFIED | Subscriber rows prove database writes, not GTM event delivery. |
| UTM parameters are captured | UNVERIFIED | No explicit UTM persistence/capture implementation was found, and no attribution report is exposed by the admin API. |
| New pages missing GTM | NOT ASSESSABLE | Four representative deployed routes passed; a complete route crawl was not available from the current analytics tooling. |

### Recommended follow-up

Run an interactive browser check in GTM Preview or browser DevTools for each conversion flow and confirm the event name and parameters reach the intended GA4/GTM destination. Add an automated smoke test for UTM landing → signup/newsletter persistence once the intended attribution storage is defined.
