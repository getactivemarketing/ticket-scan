# Customer Behavior Analysis — 2026-12-04

**Evidence used:** latest admin snapshot, activity endpoint behavior, prior daily dashboards, and repository schema/routes. The requested `customer-research` skill is not installed. Where the API cannot answer a question, this report says so explicitly.

## Current Observable State

- Registered users: **279**
- Watchlist rows: **261**
- Active newsletter subscribers: **8**
- New signups in latest rolling seven-day snapshot: **1**
- Latest daily observed watchlist additions: **0**
- Latest daily observed newsletter subscriptions: **0**
- Price alerts: **0 recorded**, but price tracking is down and this is not a behavioral signal
- Drip emails: **0 reported**, with pending users beyond scheduled windows

## Segment Definitions and Current Read

| Segment | Operational definition | Current count | Read |
|---|---|---:|---|
| Power users | At least 3 watchlist rows, or repeated activity across separate days | N/A | `/api/admin/users` exposes counts but no durable activity history in the report export |
| Casual users | 1–2 watchlist rows and no repeated activity signal | N/A | Count requires a cohort query and return-visit telemetry |
| One-time visitors | Visitor/search session with no signup or return | N/A | Visitors and anonymous sessions are not captured in the admin API |
| Newsletter-only | Active subscriber with no matching registered user | N/A | Subscriber and user tables are not joined by the current admin endpoint |
| Signed-up, no watchlist | Registered user with zero watchlist rows | N/A | Query is technically possible but not exposed in the saved snapshot |

## Questions Requested

1. **Average signup → first watchlist add:** unavailable. The activity endpoint returns only the latest 10 signups and latest 10 watchlist rows, not a complete user-level event stream. Add a query or durable `user_events` table with `signup_at` and `first_watchlist_at`.
2. **Popular events among registered vs. anonymous users:** registered watchlist signals include Harry Styles, Ariana Grande, and NBA Finals rows. Anonymous popularity is unavailable because anonymous search/view events are not collected.
3. **Correlation between alert emails and return visits:** unavailable and currently non-actionable; no alert emails have been recorded since the tracking outage and return visits are not measured.
4. **Share setting a target price:** the admin total reports zero recorded price alerts in the current state, but target-price behavior should not be promoted while the price system is down. Preserve the metric internally and label it unavailable for public reporting.
5. **Power-user journey:** not measurable end-to-end. The desired journey to instrument is landing/search → event detail → watchlist add → onsale-date revisit → outbound seller click.

## Actionable Segments

- **Registered, no watchlist:** show a short “find and save an event” onboarding path after signup; measure first successful watchlist add.
- **One watchlist item:** send a factual reminder about onsale/presale dates and venue information; do not mention price alerts.
- **Multiple watchlist items:** offer a consolidated upcoming-onsale view and venue-guide links; measure return visit and seller-link clicks.
- **Newsletter-only:** invite account creation only after the newsletter experience is verified; track source and signup completion.
- **Anonymous searchers:** improve the event-detail CTA and offer watchlist creation after the user has seen a relevant event.

## Instrumentation Needed

Implement these events with consent and only after the action succeeds:

`page_view`, `search_submitted`, `event_viewed`, `watchlist_add`, `signup_complete`, `newsletter_subscribe`, `onsale_cta_click`, `outbound_seller_click`.

Required dimensions: normalized event ID, event category, venue slug, city, page path, logged-in state, and UTM source/medium/campaign. Do not send email addresses or raw JWTs to analytics.

