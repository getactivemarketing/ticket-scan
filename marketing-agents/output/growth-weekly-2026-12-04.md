# TicketScan Growth & Retention — Week of 2026-12-04

## Executive decision

Prioritize activation and measurement before monetization: get a new user from signup to one saved event, then back to the event page for onsale timing, venue guidance, or a seller link. Keep the product free while affiliate attribution is repaired. Do not launch a premium tier around price history, alerts, predictions, or buy-timing advice while those systems are unavailable.

## Evidence snapshot

Source: deployed admin API, checked 2026-12-04; repository routes and `docs/HANDOFF.md`.

| Metric | This week | Interpretation |
|---|---:|---|
| Registered users | 279 | Verified platform total |
| New users, rolling 7 days | 1 | Low acquisition volume; channel is not exposed |
| New users, rolling 1 day | 0 | No same-day signup observed |
| Saved-event rows | 261 | Saved events, not price-tracked events |
| Active newsletter subscribers | 8 | Very small owned audience |
| Total favorites | 36 | Verified aggregate |
| Drip emails recorded | 0 | Delivery/send pipeline needs engineering review |
| Users churned, 14d+ inactive | N/A | No `last_seen_at` or complete activity stream |
| Churn rate | N/A | Denominator and activity recency unavailable |
| Average active days before churn | N/A | Not instrumented |
| Win-back success rate | N/A | No delivery/open/click/return telemetry |

## Churn analysis

The API cannot identify churned users or their last action. `/api/admin/activity` returns only the latest 10 records for each of signup, watchlist add, and newsletter subscription, so it cannot support a cohort-level churn conclusion. The latest visible records do show a meaningful activation pattern: several recent signups saved an event within roughly one minute, while other recent signups have zero saved events. This is a hypothesis, not a churn statistic.

### Priority hypotheses to test

1. Users who do not save an event during the first session have weak reasons to return.
2. The current drip sequence is not preventing churn because zero sends are recorded.
3. Saved-event users need a useful return reason tied to an onsale/presale date, venue guide, or event detail change—not a price promise.

### Prevention actions

1. Add a one-screen “find and save one event” onboarding step. Target: new accounts with zero saved events. Success: signup-to-first-save rate.
2. Add an event-date reminder surface for saved events. Target: users with an upcoming onsale or event date. Success: saved-event revisit and onsale CTA click.
3. Repair drip observability before changing copy. Target: all new users. Success: send status, delivery status, unsubscribe rate, and return visit by cohort.

## Referral program recommendation

Proceed with an invite-only beta for users with two or more saved events. Reward useful participation with a TicketScan Scout badge and early access to a future discovery or venue-guide feature; do not promise cash, premium price tools, or alerts. Full design: [referral-program-2026-12-04.md](referral-program-2026-12-04.md).

## Monetization recommendation

Affiliate-first, premium later, advertising last. First ship reliable seller-link attribution and pursue the TicketNetwork/CJ feed path in the handoff. Keep discovery, saved events, onsale/presale information, venue guides, and outbound ticket links free. Full recommendation: [pricing-monetization-2026-12-04.md](pricing-monetization-2026-12-04.md).

## Next feature launch

Launch the saved-event starter loop as a measured activation improvement: one saved event, its date, venue guide, and ticket links. Full launch plan: [launch-plan-saved-event-loop-2026-12-04.md](launch-plan-saved-event-loop-2026-12-04.md).

## Cross-agent handoffs

- Email Agent: use the [win-back sequence](win-back-sequence-2026-12-04.md); suppress copy about price alerts, price drops, or predictions.
- CRO Agent: implement the [onboarding specification](onboarding-improvements-2026-12-04.md).
- Content Agent: produce the [launch content requests](launch-content-requests-2026-12-04.md).
- Social Agent: use the [launch social plan](launch-social-plan-2026-12-04.md).
- Engineering/Analytics: add the events listed in the onboarding spec and a `last_seen_at` or durable user-event table.

## Instrumentation blockers

Add consent-aware events: `signup_complete`, `search_submitted`, `event_viewed`, `watchlist_add`, `saved_event_viewed`, `onsale_cta_click`, `outbound_seller_click`, `newsletter_subscribe`, and `referral_shared`. Include event ID, category, venue, city, page path, logged-in state, and UTM fields; never send email addresses or JWTs.
