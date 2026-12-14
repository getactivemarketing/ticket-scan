# Paid Ads Handoff to Analytics — 2026-12-14

Please provide a weekly export with one row per platform, campaign, ad group,
creative, and landing page:

- spend, impressions, clicks, CTR, CPC;
- search terms and match type for Google;
- signups, newsletter subscriptions, watchlist additions, and outbound-ticket
  clicks;
- CPA by conversion event;
- affiliate/revenue attribution and ROAS when available;
- UTM dimensions and device split.

## Instrumentation blockers

- UTM capture/persistence is not found in the frontend.
- Explicit conversion pushes are absent or unverified.
- `/onsale` is a production 404 and cannot be used as a paid destination.
- Admin totals must not be used as paid-channel performance.

## First reporting checkpoint

After instrumentation and account access are complete, collect seven days of
attributable data before reallocating spend or naming a creative winner.
