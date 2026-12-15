## TicketScan Tracking Validation — 2026-12-15

**Requested skill:** `analytics-tracking` was not available in this session. Validation used live deployed HTML checks, repository inspection, and live admin API checks.

### Results

| Check | Result | Evidence |
|---|---|---|
| GTM on homepage | PASS | Live HTML contains `GTM-T476F9S4` and the `dataLayer` bootstrap |
| GTM on dashboard | PASS | Live HTML contains the same container and bootstrap |
| GTM on compare | PASS | Live HTML contains the same container and bootstrap |
| GTM on watchlist | PASS | Live HTML contains the same container and bootstrap |
| GTM on newsletter route | FAIL | `https://www.ticketscan.io/newsletter` returned HTTP 404 |
| Signup conversion event | FAIL / unverified | No explicit `dataLayer.push` or first-party analytics event after successful signup found in frontend source |
| Watchlist-add event | FAIL / unverified | No explicit conversion event after successful add found in frontend source |
| Price-comparison event | FAIL / unverified | No event contract or aggregate endpoint found; price tracking is also down |
| Newsletter-subscribe event | FAIL / unverified | Subscription API exists, but no event push or attribution reporting was found |
| UTM capture | NOT FOUND | No UTM parsing/persistence or reporting endpoint found |
| Top pages / bounce rate | NOT AVAILABLE | No pageview or bounce-rate aggregate endpoint found |
| Admin alerts endpoint | PASS, empty | HTTP 200 with `total: 0`; this does not restore price tracking |
| Price-history freshness | FAIL / known outage | 202 records; latest record is `2026-07-24T20:01:07Z` |
| Drip delivery reporting | FAIL / FLAG | Empty sent-stat array; 20 pending users |

### Immediate Follow-ups

1. Add a small typed analytics helper that pushes events only after confirmed API success: `signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, and `outbound_seller_click`.
2. Capture first-touch UTM parameters without sending email addresses, auth tokens, target prices, raw API responses, or price-related fields to GTM.
3. Add daily first-party aggregates for visitors, pageviews, funnel conversions, seller clicks, and UTM dimensions.
4. Fix or intentionally remove the broken `/newsletter` route.
5. Validate tags and triggers in GTM Preview/Tag Assistant; HTML presence proves installation, not firing.
6. Investigate the drip cron and SMTP delivery logs before triggering a campaign.
