# Customer Behavior Analysis — 2027-01-01

**Method:** Manual fallback because `customer-research` is not installed. Evidence comes from the latest admin snapshots and prior complete cohort analysis. Counts describe registered users and saved items; anonymous traffic, session returns, and price-alert behavior are not measurable.

## Observable Segments

| Segment | Definition | Count | Share of 285 users | Interpretation |
|---|---|---:|---:|---|
| Power users | 3+ saved rows | 17 in latest complete cohort | 6.0%* | Small high-intent cohort; return frequency unknown |
| Casual users | 1–2 saved rows | 144 in latest complete cohort | 50.5%* | Largest measurable engaged group; serve timing and venue utility |
| Registered, no saved item | 0 saved rows | 123 in latest complete cohort | 43.2%* | Primary activation opportunity |
| Any saved item | 1+ saved rows | 161 in latest complete cohort | 56.5%* | Current measurable engagement |
| One-time visitors | Anonymous search/view with no return | N/A | N/A | No anonymous/session telemetry |
| Newsletter-only | Subscriber without matching account | N/A | N/A | No join/report endpoint |

\*Segment shares use the latest complete 284-user cohort snapshot; the current total is 285, so these are directional until a fresh cohort query is available.

## Requested Questions

1. **Signup to first save:** unavailable. The API lacks a complete cohort query joining signup and first-watchlist timestamps.
2. **Registered vs. anonymous popularity:** registered saved rows repeatedly point to New York/Brooklyn/Queens, Philadelphia, Orlando, Chicago, and Madison Square Garden/Barclays Center. Anonymous popularity is unavailable.
3. **Alert emails and return visits:** unavailable and non-actionable. Price data is stale, triggered alerts are zero, and return sessions are not tracked.
4. **Target-price share:** prior complete snapshot showed 0 of 265 rows with a non-null target price. Treat this as a disabled/unusable feature signal, not evidence of user preference.
5. **Most engaged journey:** not measurable end-to-end. The journey to instrument is search → event view → save → onsale/presale revisit → venue guide or seller click.

## Recommended Activation Test

- **Audience:** registered users with zero saved rows.
- **Treatment:** a post-signup module with city/category shortcuts, a factual event date plus onsale/presale timing where available, and a venue-guide link.
- **Primary success event:** confirmed `watchlist_add`.
- **Secondary events:** `event_viewed`, `onsale_cta_click`, `venue_guide_opened`, and second-session return.
- **Guardrail:** no price-alert, price-trend, or buy-timing language.

## Measurement Requirements

1. Add success events only after the server action succeeds: `signup_complete`, `event_viewed`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click`.
2. Add a cohort query exposing `signup_at`, `first_watchlist_at`, and `second_session_at`.
3. Capture first-touch and latest-touch UTM values without sending email addresses, JWTs, target prices, or raw API payloads to GTM.
4. Add activity pagination or a durable event table; the current limited activity feed cannot answer behavior questions.
