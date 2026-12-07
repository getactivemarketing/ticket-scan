## TicketScan Tracking Validation — 2026-12-07

### Results

| Check | Result | Evidence / limitation |
|---|---|---|
| GTM loads on homepage | PASS | Live HTML contains `GTM-T476F9S4`, the GTM loader, `dataLayer`, and the noscript iframe. |
| GTM loads on dashboard | PASS | Live HTML contains the same GTM container and loader. |
| GTM loads on venue page | PASS | Live HTML contains the same GTM container and loader. |
| Signup event fires | UNVERIFIED | A non-interactive fetch cannot observe event delivery; no explicit conversion push was found in the inspected frontend source. |
| Watchlist-add event fires | UNVERIFIED | Same limitation; no explicit `dataLayer.push`/`gtag` conversion wiring was found. |
| Price-comparison event fires | UNVERIFIED | Same limitation; no event-delivery evidence exists in the admin API or inspected source. |
| Newsletter-subscribe event fires | UNVERIFIED | Same limitation; subscriber records do not prove GTM event delivery. |
| UTM parameters captured | UNVERIFIED | No explicit UTM persistence/capture implementation was found in the inspected frontend source, and no attribution report is exposed by the admin API. |

### Recommended follow-up

Run an interactive browser check in GTM Preview or browser DevTools for each conversion flow and confirm the event name and parameters reach the GA4/GTM destination. Add an automated smoke test for UTM landing → signup/newsletter persistence once the intended attribution storage is defined.
