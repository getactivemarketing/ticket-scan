# Customer Behavior Analysis — 2026-12-25

**Method:** Manual fallback for the unavailable `customer-research` skill. Evidence comes from the deployed admin API snapshot, current daily dashboard, and source limitations. Counts describe saved items and registered users; they do not describe anonymous traffic or price tracking.

## Observable Segments

| Segment | Definition | Count | Share of 284 users | Interpretation |
|---|---|---:|---:|---|
| Power users | 3+ saved watchlist rows | 17 | 6.0% | Small high-intent cohort; return frequency is unknown |
| Casual users | 1–2 saved rows | 144 | 50.7% | Largest measurable engaged group; serve event timing and venue utility |
| Registered, no saved item | 0 saved rows | 123 | 43.3% | Primary activation opportunity |
| Any saved item | 1+ saved rows | 161 | 56.7% | Current measurable product engagement |
| One-time visitors | Anonymous search/view with no return | N/A | N/A | No anonymous/session telemetry |
| Newsletter-only | Subscriber without matching account | N/A | N/A | No join/report endpoint; 8 active subscribers total |

## Answers to the Requested Questions

1. **Average time from signup to first save:** unavailable. The API has signup and watchlist timestamps but no complete cohort query, and the activity endpoint returns only 20 recent rows.
2. **Registered vs. anonymous popularity:** registered saved rows point to New York/Brooklyn/Queens, Philadelphia, Orlando, Chicago, and Atlanta, with Madison Square Garden and Barclays Center recurring. Anonymous popularity is unavailable.
3. **Alert-email / return-visit correlation:** unavailable and non-actionable. Triggered alerts are zero, price data is stale, and return visits are not tracked.
4. **Target-price share:** 0 of 265 current watchlist rows has a non-null target price. Treat this as a disabled/unusable feature signal, not proof that users do not want budgets.
5. **Most engaged user journey:** not measurable end-to-end. The journey to instrument is landing/search → event view → save → onsale/presale revisit → venue guide or outbound seller click.

## Behavioral Interpretation

- The 123-user no-save cohort is large enough to justify a focused activation test, but not large enough to assume why users stopped. Ask for a city/category or immediately offer a search after signup.
- Casual users need a low-friction reason to return: saved event organization, onsale/presale timing, and venue sections/capacity.
- Power users need organization rather than more generic content: upcoming-event grouping, venue-guide links, and factual reminders.
- The top saved-event rows are tie-heavy at 2 saves. Use them to prioritize research and QA, not to claim market demand.

## Recommended Activation Test

**Audience:** registered users with zero saved rows.  
**Entry:** first logged-in session or next return.  
**Treatment:** “Find an event to save” module with city/category shortcuts, onsale/presale timing, and a venue-guide link.  
**Success event:** confirmed `watchlist_add`.  
**Secondary event:** `event_viewed`, then second-session return after a saved item.  
**Guardrail:** no price-alert or price-timing language while product status remains restricted.

## Measurement Requirements

1. Add `signup_complete`, `event_viewed`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click` only after successful actions.
2. Add a cohort query with `signup_at`, `first_watchlist_at`, and `second_session_at`.
3. Capture first-touch and latest-touch UTM fields without sending email addresses, JWTs, target prices, or raw API payloads to GTM.
4. Add activity pagination or a durable event table; the current 20-row endpoint cannot answer behavior questions.

## Handoffs

- **CRO:** own the no-save cohort and first-save experience.
- **Growth:** define activation as first save, then measure second-session return.
- **Email:** repair delivery/reporting before evaluating sequence performance.
- **Content/SEO:** use event timing, venue facts, seating guidance, and city intent as the current utility proposition.
