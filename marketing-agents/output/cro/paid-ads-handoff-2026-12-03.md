# Paid Ads → CRO Handoff — 2026-12-03

## Production checks

Read-only checks returned HTTP 200 for the homepage, dashboard, onsale page,
World Cup page, and MetLife venue guide.

## Priority CRO checks before paid spend

1. Confirm mobile CTA behavior for **Find events** and **See where to buy**.
2. Verify `search_submit`, registration, newsletter success, watchlist add, and outbound seller-click events fire once and retain UTMs.
3. Give each ad variation a unique `utm_content` value and confirm it survives the route to the conversion event.
4. Match each ad to its destination: onsale/presale ads → `/onsales`, broad discovery → `/dashboard`, venue ads → the matching venue guide.
5. Keep landing-page copy within supported product claims. Do not promise price tracking, price history, price alerts, buy/wait calls, savings, or TicketScan price data.

## Measurement blocker

The analytics handoff says the site currently pushes no reliable first-party
conversion events. Paid-platform spend and conversion exports were also not
available to this run, so there is no evidence-based landing-page winner yet.
