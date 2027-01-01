# Analytics Tracking Audit — 2027-01-01

**Method:** Manual source inspection and live route checks. The requested `analytics-tracking` skill is not installed.

## Findings

| Check | Result | Evidence / implication |
|---|---|---|
| GTM container | PASS: presence only | `GTM-T476F9S4` is in the root layout and sampled live HTML; runtime firing was not observable without GTM/GA access. |
| Site-wide placement | PASS | Root layout includes script and noscript placement. |
| Core routes | PASS | Homepage, dashboard, compare, register, watchlist, and onsale routes returned HTTP 200 in the latest validation. |
| Signup event | GAP | No confirmed `dataLayer.push`, `gtag`, or named event after successful registration. |
| Watchlist-add event | GAP | Watchlist API call exists, but no confirmed analytics success event. |
| Comparison event | GAP | Compare flow exists, but no durable event telemetry is verified; do not use current comparison rows as a performance metric. |
| Newsletter event | GAP | Subscribe API call exists, but no confirmed analytics success event. |
| Seller outbound click | GAP | Links exist, but outbound conversion tracking is not verified. |
| Search / event view / venue guide / onsale | GAP | These are required for the real user journey but are not verified as named events. |
| UTM capture | GAP | No persistence/export was found; channel and campaign conversion reporting are unavailable. |
| Admin reconciliation | GAP | No daily bridge reconciles backend rows, analytics events, and campaign sources. |

## Recommended Event Contract

Emit only after the underlying action succeeds:

- `search_started`: route family, query type, city/category if non-sensitive
- `event_viewed`: event type, venue slug, source surface
- `venue_guide_opened`: venue slug, source surface
- `onsale_opened`: event/route identifier, timing-type
- `watchlist_added`: event identifier, venue, source surface
- `signup_completed`: signup method and source surface; never email or JWT
- `newsletter_subscribed`: source surface; never email
- `outbound_seller_click`: seller name, event/venue identifier, source surface

Persist first-touch and latest-touch UTM fields with consent controls. Never send email addresses, JWTs, target prices, or raw API payloads to GTM.

## Priority Order

1. Add and validate `signup_completed`, `watchlist_added`, and `outbound_seller_click` in GTM Preview/GA4 DebugView.
2. Add UTM persistence and a read-only export for the daily agent.
3. Add search/event/venue/onsale events to explain the pre-purchase journey.
4. Add daily aggregates by date, route family, source, and event name.
5. Add a backend cohort query for signup → first save → second session.
6. Add drip delivery fields: attempted, sent, failed, provider message ID, and last error.

## Data Quality Guardrails

- Keep `N/A` distinct from zero in reports.
- Do not infer traffic from registered-user or watchlist totals.
- Treat 202 historical price rows as stale operational data, not current product performance.
- Do not trigger the drip campaign manually during this audit; the endpoint reports 20 pending users and zero sent-stat rows, so delivery state needs investigation first.
