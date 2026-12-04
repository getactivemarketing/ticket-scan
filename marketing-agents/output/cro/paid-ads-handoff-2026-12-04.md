# Paid Ads → CRO Handoff — 2026-12-04

## Production checks

Read-only checks returned HTTP 200 for the homepage, dashboard, onsale page,
and MetLife venue guide. `/world-cup-2026/` returned HTTP 308 to the canonical
no-slash URL, which returned HTTP 200.

## Priority CRO checks before paid spend

1. Confirm mobile CTA behavior for **Find events** and **See where to buy**.
2. Implement and verify success events for signup, watchlist add, newsletter subscribe, and outbound seller click; each should fire once.
3. Preserve `utm_source`, `utm_campaign`, and unique `utm_content` values through the route to each conversion.
4. Match each ad to its destination: onsale/presale ads → `/onsales`, broad discovery → `/dashboard`, venue ads → the matching venue guide.
5. Keep landing-page and ad copy within supported product claims. Do not promise price tracking, price history, price alerts, buy/wait calls, savings, or TicketScan price data.

## Measurement blocker

The 2026-12-04 analytics validation reports GTM loading but custom conversion
events and UTM attribution unavailable or not implemented. Paid-platform spend
and conversion exports are also unavailable, so there is no evidence-based
landing-page winner or paid-channel ROAS to report today.
