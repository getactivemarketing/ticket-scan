# Customer Behavior Analysis — 2026-12-18

**Evidence:** latest saved admin/API reports, current schema/route checks, and the 2026-12-18 daily dashboard. The requested `customer-research` skill was unavailable, so this is a manual, evidence-labeled analysis.

## Observable Segments

| Segment | Definition | Current evidence | Read |
|---|---|---:|---|
| Power users | 3+ watchlist rows | 17 | Small high-intent cohort; return frequency is unknown |
| Casual users | 1–2 watchlist rows | 142 | Largest measurable engaged group; serve onsale/venue utility |
| Registered, no watchlist | 0 watchlist rows | 123 | Primary activation opportunity |
| Active watchlist users | Distinct users represented in current watchlist export | 159 | 56.4% of 282-user prior cohort; current total is 283 |
| One-time visitors | Anonymous search/view with no return | N/A | No anonymous telemetry |
| Newsletter-only | Subscriber without matching account | N/A | No join/report endpoint |

## Answers to the Requested Questions

1. **Signup to first watchlist add:** unavailable. The current reporting layer does not expose a complete user-event sequence or cohort query.
2. **Registered vs. anonymous popularity:** registered watchlist rows concentrate in New York, Chicago, Las Vegas, Philadelphia, and Toronto; anonymous popularity is unavailable. Top observed venue signals include Madison Square Garden, Sphere, AT&T Stadium, Barclays Center, Scotiabank Arena, and Wrigley Field.
3. **Alert email / return-visit correlation:** unavailable and currently non-actionable. Alerts have no current records and return visits are not measured.
4. **Target-price share:** the latest saved analysis found 0 of 262 rows with a non-null target price. Treat this as a disabled/unusable-feature signal, not a customer preference conclusion.
5. **Power-user journey:** not measurable end-to-end. The journey to instrument is landing/search → event view → save → onsale/presale revisit → venue guide or outbound seller click.

## Behavioral Interpretation

- The clearest measurable split is **123 registered users without a saved item versus 159 users represented in a watchlist**. The product should make the first save easy and useful without depending on unavailable price features.
- Casual users should receive factual utility: event date, onsale/presale timing, venue sections, capacity, and access tips.
- Power users need organization: a consolidated saved-events view, upcoming onsale/presale dates, and venue-guide links.
- The one signup and one watchlist addition observed on 2026-12-18 are encouraging but too small to identify a durable trend.

## Action Plan

1. Add a post-signup route that asks for a city/category or lets the user search immediately.
2. Measure `signup_complete`, `event_viewed`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click` only after successful actions.
3. Add a cohort query for `signup_at`, `first_watchlist_at`, and repeat activity.
4. Store first-touch and latest-touch UTM fields without sending email addresses, JWTs, target prices, or raw API payloads to analytics.
5. Build factual saved-event reminders around onsale/presale dates; exclude price-alert language while product status remains restricted.

## Handoff

- **CRO:** prioritize the no-watchlist cohort and first-save path.
- **Growth:** define activation as first successful saved event plus a second return action once event telemetry exists.
- **Email:** repair delivery/reporting before evaluating sequence performance.
- **Content/SEO:** use city, event timing, venue facts, and seating guidance as the current utility proposition.
