# TicketScan Tracking Audit — 2026-12-18

**Result:** Partial pass. GTM is installed on sampled live routes; first-party conversion telemetry, UTM attribution, and analytics reporting remain missing or unverified.

## Audit Results

| Check | Result | Evidence / implication |
|---|---|---|
| GTM on homepage | PASS | `GTM-T476F9S4` present |
| GTM on dashboard | PASS | Shared layout injects the container |
| GTM on compare | PASS | Shared layout injects the container |
| GTM on register | PASS | Shared layout injects the container |
| GTM on watchlist | PASS | Shared layout injects the container |
| GTM on venue page | PASS | Shared layout injects the container |
| Signup event | FAIL / unverified | No explicit `dataLayer.push` or `gtag()` after successful signup |
| Watchlist-add event | FAIL / unverified | No explicit conversion event after successful add |
| Newsletter event | FAIL / unverified | No explicit conversion event after successful subscribe |
| Onsale CTA | Missing / unverified | No durable event contract or aggregate endpoint; `/onsale` has had a live 404 check |
| Outbound seller click | Missing / unverified | No durable event contract or aggregate endpoint |
| Price-comparison event | Unavailable | Feature is down; keep price-related public claims disabled |
| UTM capture/persistence | NOT FOUND | No frontend persistence or admin attribution report |
| Cross-domain tracking | NOT VERIFIABLE | No GTM Preview/Tag Assistant evidence or container export |
| Admin/API reconciliation | PARTIAL | Product totals exist; visitors and conversions do not |
| Drip delivery reporting | FAIL / FLAG | Empty sent-stat array; 20 pending users |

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

1. Add a small typed analytics helper that safely checks `window.dataLayer` and pushes only after confirmed API success.
2. Capture first-touch and latest-touch `utm_source`, `utm_medium`, and `utm_campaign` without storing sensitive data.
3. Add a read-only daily aggregate for visitors, pageviews, searches, event views, signups, watchlist adds, newsletter subscriptions, onsale clicks, seller clicks, and UTM dimensions.
4. Add complete pagination or a durable event table; the current activity endpoint’s 20-row view cannot support weekly behavior analysis.
5. Validate the contract in GTM Preview/Tag Assistant, then reconcile a controlled test cohort against backend rows.
6. Verify `/onsale` before using it in campaigns; remove broken links from campaign calendars until restored.
7. Add drip health fields for eligible users, due sends, successful sends, failures, last attempt, and SMTP response.

## Priority

- **P0:** signup, watchlist-add, newsletter, onsale, and seller-click events; UTM persistence.
- **P1:** daily aggregate/reporting endpoint and activity pagination.
- **P1:** drip health and delivery observability.
- **P2:** cross-domain validation and page-template reporting.
