# TicketScan Tracking Audit — 2026-12-04

**Result:** GTM container load passes; conversion instrumentation and UTM reporting fail or are not verifiable.

## Audit Results

| Check | Result | Evidence / implication |
|---|---|---|
| GTM on homepage | PASS | `GTM-T476F9S4` present in live HTML |
| GTM on dashboard | PASS | Container injected from shared layout |
| GTM on watchlist | PASS | Container present; action event absent |
| Signup event | FAIL | No explicit `dataLayer.push` after successful signup |
| Watchlist-add event | FAIL | No explicit conversion event after successful add |
| Newsletter-subscribe event | FAIL | No explicit conversion event after successful subscribe |
| Outbound seller click | FAIL / unverified | No durable event found in source audit |
| Price-comparison event | Unavailable | Feature is down; do not implement public price claims around it |
| UTM capture/persistence | NOT FOUND | No source-attribution fields or reporting endpoint |
| Cross-domain tracking | NOT VERIFIABLE | No configured validation evidence |
| Admin/API reconciliation | PARTIAL | Product totals exist; visitor and conversion totals do not |

## Priority Implementation

1. Add a small typed analytics helper that safely checks `window.dataLayer` and pushes only after confirmed success.
2. Implement `signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, and `outbound_seller_click`.
3. Capture UTM parameters on first landing, persist them for the session or attribution window, and attach them to signup/newsletter records without storing sensitive data.
4. Add daily admin aggregates: unique visitors, pageviews, searches, event views, signups, watchlist adds, newsletter subscribes, outbound clicks, and UTM dimensions.
5. Validate in GTM Preview/Tag Assistant, then compare event counts against backend rows for a controlled test cohort.

## Suggested Event Contract

```ts
type TicketScanEvent =
  | { event: 'signup_complete'; method: 'email' }
  | { event: 'watchlist_add'; event_id: string; category?: string }
  | { event: 'newsletter_subscribe'; source?: string }
  | { event: 'onsale_cta_click'; event_id: string }
  | { event: 'outbound_seller_click'; event_id: string; seller: string };
```

Do not send email addresses, authorization tokens, target prices, or raw API responses to GTM. Price-related events should remain disabled until the underlying product is operational and approved for public claims.

