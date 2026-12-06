## TicketScan Tracking Validation — 2026-12-06

### Results

| Check | Result | Evidence / limitation |
|---|---|---|
| GTM loads on homepage | PASS | Live HTML contains `GTM-T476F9S4`, the GTM loader, and the noscript iframe. |
| GTM loads on dashboard | PASS | Live HTML contains the same GTM container and loader. |
| GTM loads on venue page | PASS | Live HTML contains the same GTM container and loader. |
| Signup event fires | UNVERIFIED | No event payload can be observed from a non-interactive fetch; local source search found GTM setup but no explicit conversion push. |
| Watchlist-add event fires | UNVERIFIED | Same limitation; admin activity confirms historical watchlist actions but not GTM event delivery. |
| Price-comparison event fires | UNVERIFIED | Same limitation; no event-delivery evidence in the admin API or static source. |
| Newsletter-subscribe event fires | UNVERIFIED | Same limitation; admin activity confirms historical newsletter records but not GTM event delivery. |
| UTM parameters captured | UNVERIFIED | No explicit UTM persistence/capture implementation was found in the inspected frontend source; no traffic-source report is exposed by the admin API. |

### Recommended follow-up

Run an interactive browser check in GTM Preview or browser DevTools for each conversion flow, and confirm that the event name and required parameters reach the GA4/GTM destination. Add a small automated smoke test for UTM landing → signup/newsletter persistence once the intended attribution storage is defined.
