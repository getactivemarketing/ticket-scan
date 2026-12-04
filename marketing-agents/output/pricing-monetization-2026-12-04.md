# Pricing & Monetization Recommendation — 2026-12-04

## Decision

Use an affiliate-first sequence: seller-link attribution and TicketNetwork/CJ feed work now; premium later; advertising last.

## Why

The current product has verified free value in event discovery, saved events, venue guides, onsale/presale details, and outbound ticket links. Price history, price alerts, comparisons, and buy-timing recommendations are not reliable enough to sell or promote. A paywall around them would create both a trust and fulfillment problem.

## Sequence

1. Add outbound-click attribution: event, seller, placement, session, UTM, and commission reconciliation.
2. Pursue the TicketNetwork/CJ feed in `docs/affiliate-programs-2026-10.md`.
3. Keep core discovery and planning features free.
4. Revisit a $5–8/month or $49–69/year tier only for durable organization/discovery features: advanced filters, saved-list organization, exports, or early venue-guide access.
5. Test clearly labeled, non-intrusive ads only after page speed and affiliate conversion are understood.

## Premium gate

Do not build checkout until there is a real paid feature, seven days of clean entitlement telemetry, billing/cancellation/refund terms, restore-purchase support, and a 30-day reliability window.

## Metrics

Primary: seller-link click-through and attributed commission per active user. Guardrails: page speed, signup completion, unsubscribe rate, support contacts, and false product claims. Do not use “price saved” or price-performance statistics.
