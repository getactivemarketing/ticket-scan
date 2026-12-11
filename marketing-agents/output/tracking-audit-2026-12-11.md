# TicketScan Tracking Audit — 2026-12-11

**Result:** GTM installation passes on representative live pages. First-party conversion instrumentation and UTM reporting are still absent or unverified. The admin alerts endpoint has recovered to HTTP 200 but returns an empty result; this does not restore price tracking.

## Audit Results

| Check | Result | Evidence / implication |
|---|---|---|
| GTM on homepage | PASS | Live HTML contains `GTM-T476F9S4` |
| GTM on dashboard | PASS | Live HTML contains the same container |
| GTM on watchlist | PASS | Live HTML contains the same container |
| Signup event | FAIL / not found | No explicit `dataLayer.push` after successful signup in frontend source |
| Watchlist-add event | FAIL / not found | No explicit conversion event after successful add |
| Newsletter-subscribe event | FAIL / not found | No explicit conversion event after successful subscribe |
| Onsale CTA | NOT FOUND | No durable event contract or aggregate endpoint |
| Outbound seller click | FAIL / unverified | No durable event contract or aggregate endpoint |
| UTM capture/persistence | NOT FOUND | No UTM parsing/persistence or attribution field found |
| Cross-domain tracking | NOT VERIFIABLE | No Tag Assistant/preview evidence or configured validation |
| Admin/API reconciliation | PARTIAL | User, watchlist, and newsletter totals exist; visitor and conversion totals do not |
| `/api/admin/alerts` | PASS endpoint, empty data | Live response HTTP 200, `total: 0`; product-status outage still applies |
| Price-history freshness | FAIL / known outage | Latest records remain from July 24, 2026 |
| Drip delivery reporting | FAIL/FLAG | Empty sent-stats array; pending users exceed scheduled windows |

## Priority Implementation

1. Add a small typed analytics helper that checks `window.dataLayer` and pushes only after confirmed API success.
2. Implement `signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, and `outbound_seller_click`.
3. Capture first-touch UTM parameters and attach them to signup/newsletter records without storing sensitive data.
4. Add daily first-party aggregates for pageviews, unique visitors, searches, event views, signups, watchlist adds, newsletter subscribes, onsale clicks, seller clicks, and UTM dimensions.
5. Validate in GTM Preview/Tag Assistant, then reconcile a controlled test cohort against backend rows.

## Suggested Event Contract

```ts
type TicketScanEvent =
  | { event: 'signup_complete'; method: 'email' }
  | { event: 'watchlist_add'; event_id: string; category?: string }
  | { event: 'newsletter_subscribe'; source?: string }
  | { event: 'onsale_cta_click'; event_id: string }
  | { event: 'outbound_seller_click'; event_id: string; seller: string };
```

Do not send email addresses, authorization tokens, target prices, raw API responses, or price-related fields to GTM. Keep price-related product claims disabled until the underlying feeds are operational and approved.
