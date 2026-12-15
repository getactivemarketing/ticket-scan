# CRO Handoff from Paid Ads — 2026-12-15

## Measurement blockers

The daily analytics report says the current stack cannot verify pageviews,
traffic source, UTM attribution, or first-party conversion events. Before
optimizing paid traffic, instrument and test:

1. Landing-page view with `utm_source`, `utm_medium`, `utm_campaign`, and
   `utm_content` retained through the session.
2. Signup completion.
3. Watchlist add.
4. Newsletter subscribe.
5. Outbound click to a ticket seller.
6. Venue-guide CTA click.

Record event name, page path, campaign parameters, and timestamp. Verify each
event in the browser and in the analytics destination with a tagged test visit.

## Landing-page notes

- Broad discovery creative should land on a page that makes the next action
  obvious: find an event or search by city/category.
- Onsale creative should land on a page with the event's verified onsale or
  presale timing near the primary CTA.
- Venue creative should land on the matching venue guide, with seating and
  capacity facts visible before the outbound ticket link.
- Avoid sending ad traffic to an unavailable standalone `/newsletter` route;
  the analytics handoff reports HTTP 404 there.

## Success criterion

Do not judge creative on CTR alone. Wait until each destination can report
landing-page sessions and at least one trustworthy downstream conversion or
outbound-click event.
