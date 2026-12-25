# TicketScan Tracking Audit — 2026-12-25

**Result:** Partial pass. GTM is present on sampled live routes, but first-party conversion telemetry, UTM attribution, anonymous traffic reporting, and email delivery reporting remain missing or unverified.

## Audit Results

| Check | Result | Evidence / implication |
|---|---|---|
| GTM on homepage | PASS | `GTM-T476F9S4` present |
| GTM on dashboard | PASS | Shared root layout injects the container |
| GTM on compare | PASS | Shared root layout injects the container |
| GTM on register | PASS | Shared root layout injects the container |
| GTM on watchlist | PASS | Shared root layout injects the container |
| GTM on venue page | PASS | Shared root layout injects the container |
| Signup event | FAIL / unverified | No explicit post-success `dataLayer.push` or `gtag()` found |
| Watchlist-add event | FAIL / unverified | API action exists; no durable conversion event found |
| Newsletter event | FAIL / unverified | API action exists; no durable conversion event found |
| Onsale CTA | Missing / unverified | No durable event contract or aggregate endpoint |
| Outbound seller click | Missing / unverified | No durable event contract or aggregate endpoint |
| Price-comparison event | Unavailable | Price feature is down; public claims remain disabled |
| UTM capture/persistence | NOT FOUND | No frontend persistence or admin attribution report |
| Cross-domain tracking | NOT VERIFIABLE | No GTM Preview/Tag Assistant evidence or container export |
| Admin/API reconciliation | PARTIAL | Product totals exist; visitors and conversions do not |
| Drip delivery reporting | FAIL / FLAG | Empty sent-stat array; 20 pending users |

## This Week’s Data Reconciliation

- Live `/api/admin/stats`: 284 users, 265 watchlist rows, 8 active subscribers, 0 triggered alerts.
- Live `/api/admin/price-history`: 202 rows, newest row `2026-07-24T20:01:07Z`; historical-only.
- Live `/api/admin/drip-stats`: no sent-stat rows; 20 pending users.
- Live `/api/admin/alerts`: HTTP 200, zero rows.
- The daily dashboard reports visitor/page-view/source fields as unavailable, consistent with source inspection.

## Required Event Contract

Implement only after successful action completion:

```ts
type TicketScanEvent =
  | { event: 'signup_complete'; method: 'email' }
  | { event: 'event_viewed'; event_id: string; category?: string }
  | { event: 'watchlist_add'; event_id: string; category?: string }
  | { event: 'newsletter_subscribe'; source?: string }
  | { event: 'onsale_cta_click'; event_id: string }
  | { event: 'outbound_seller_click'; event_id: string; seller: string };
```

Do not send email addresses, authorization tokens, target prices, raw API responses, or price-related fields to GTM.

## Implementation Recommendations

1. Add a small typed analytics helper that checks `window.dataLayer` and pushes only after confirmed API success.
2. Capture first-touch and latest-touch `utm_source`, `utm_medium`, and `utm_campaign` without sensitive data.
3. Add a read-only daily aggregate for visitors, pageviews, searches, event views, signups, watchlist adds, newsletter subscriptions, onsale clicks, seller clicks, and UTM dimensions.
4. Add complete pagination or a durable event table; the current 20-row activity view cannot support weekly behavior analysis.
5. Validate the contract in GTM Preview/Tag Assistant, then reconcile a controlled test cohort against backend rows.
6. Verify `/onsale` before using it in campaigns; remove broken links until restored.
7. Add drip health fields for eligible users, due sends, successful sends, failures, last attempt, and SMTP response.

## Priority

- **P0:** signup, watchlist-add, newsletter, onsale, and seller-click events; UTM persistence.
- **P1:** daily aggregate/reporting endpoint, activity pagination, and drip-health reporting.
- **P2:** cross-domain validation and page-template reporting.
