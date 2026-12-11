# Customer Behavior Analysis — 2026-12-11

**Evidence:** live `/api/admin/stats`, `/users`, `/watchlist`, `/activity`, `/newsletter`, `/popular-events`, and `/drip-stats` responses; repository routes/schema; deployed-site checks. The requested `customer-research` skill is not installed, so this is a manual evidence-based analysis.

## Observable Segments

| Segment | Operational definition | Current count | Interpretation |
|---|---|---:|---|
| Power users | 3+ watchlist rows | 17 | Small but identifiable activation target; return frequency is unknown |
| Casual users | 1–2 watchlist rows | 142 | Largest known engaged cohort; give onsale/venue utility |
| Registered, no watchlist | 0 watchlist rows | 123 | Primary activation opportunity |
| Active watchlist users | Distinct users represented in 262 rows | 159 | 56.4% of registered users, using current export counts |
| One-time visitors | Anonymous search/view with no return | N/A | No anonymous telemetry |
| Newsletter-only | Active subscriber with no matching account | N/A | Current endpoints cannot join these tables |

## Answers to Requested Questions

1. **Average signup to first watchlist add:** unavailable. Signup and watchlist timestamps exist in separate tables, but no cohort query or durable user-event export is exposed. Add `first_watchlist_at` or compute it in an admin report.
2. **Popular events/venues among registered vs. anonymous users:** registered-user watchlist concentration is strongest in New York (31 rows), Chicago (18), Las Vegas (16), Philadelphia (13), and Toronto (12). Top venues are Madison Square Garden (23), Sphere (12), AT&T Stadium (8), Barclays Center (8), Scotiabank Arena (8), and Wrigley Field (8). Anonymous popularity is unavailable.
3. **Correlation between alert emails and return visits:** unavailable and currently non-actionable. The alert endpoint returns zero rows, price tracking is down, and return visits are not measured.
4. **Percentage setting a target price:** 0 of 262 current watchlist rows have a non-null target price. Do not interpret this as preference data while the pricing feature is unavailable; it may reflect disabled/unusable functionality.
5. **Power-user journey:** not measurable end-to-end. The intended journey to instrument is landing/search → event view → watchlist add → onsale/presale revisit → venue guide or outbound seller click. The current data confirms rows, not the sequence or repeat visits.

## Recent Activity

Since Dec. 4, the activity endpoint shows 3 signups and 1 watchlist add: the latest signup added “RUSH: Fifty Something” at Rogers Place. No newsletter subscriptions were recorded in that window.

## Recommended Actions

- **Activation:** On signup success, show a single “Find and save an event” path with a city/category shortcut and a venue-guide link.
- **Casual users:** Add a saved-event view with onsale/presale dates and venue facts; measure repeat visits and seller-link clicks.
- **Power users:** Offer an upcoming-event/onsale digest based on saved rows, not unavailable price intelligence.
- **Newsletter-only:** Keep the account invitation secondary until newsletter delivery and source attribution are verified.
- **Analytics:** Add pageview, search, event-view, watchlist-add, signup-complete, newsletter-subscribe, onsale CTA, and outbound seller events. Persist UTM source/medium/campaign.
