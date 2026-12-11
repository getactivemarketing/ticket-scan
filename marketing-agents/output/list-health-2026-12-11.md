# TicketScan List Health — 2026-12-11

Status: diagnostic report; no records were deleted or changed.

## Verified counts

- Active newsletter subscribers: **8**.
- Total newsletter records: **8**.
- Subscriber rows marked inactive: **0 returned by the admin endpoint**.
- Subscriber sources: **site-footer 5, onsales 1, homepage 1, test 1**.
- Registered users: **282**.
- Users in the drip endpoint’s pending sample: **20**; this endpoint is capped at 20.

The list includes at least two clearly non-production/test sources (`test` and `api-test` appears in the admin data). Do not mail those records until they are manually classified.

## Segmentation status

| Segment | Size | Status |
|---|---:|---|
| Active email open in last 30 days | Unknown | No open events stored |
| At-risk, no open in 30–60 days | Unknown | No open events stored |
| Dormant, no open in 60+ days | Unknown | No open events stored |
| World Cup interested | 0 verified | No visit/source-interest field exposed; do not infer from current rows |
| High-value, multiple watchlist items | Unknown | No safe join/reporting endpoint for consented email segmentation |
| Hard bounces / invalid emails | Unknown | No bounce validation or suppression table exposed |

## Recommendations

1. Add `marketing_consent_at`, `unsubscribed_at`, `last_seen_at`, and a suppression reason to the user/subscriber model.
2. Add a campaign-event table for delivered, bounced, opened, clicked, complained, unsubscribed, watchlist-added, and outbound-seller-clicked events.
3. Validate addresses and suppress hard bounces before any send. Do not remove records automatically from this report.
4. Separate test addresses from production audiences with an explicit `is_test` flag.
5. Re-run segmentation after at least 30 days of event collection; until then, report unknown rather than estimating engagement.
