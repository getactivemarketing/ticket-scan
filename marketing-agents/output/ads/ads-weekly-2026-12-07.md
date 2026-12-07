# Paid Ads Weekly Report — Week of 2026-12-07

## Status

**Measurement hold; launch-ready test prepared, not uploaded.** No authenticated
Google Ads or Meta Ads reporting or write connection is available in the
workspace. No spend, campaign delivery, audience, budget, CPA, ROAS, or
platform conversion data can be verified.

All public copy follows `marketing-agents/PRODUCT-STATUS.md`: it uses event
discovery, onsale/presale timing, venue guidance, and seller links only. It
does not mention price tracking, price history, alerts, savings, buy timing, or
TicketScan-generated price data.

## Summary

| Metric | This Week | Last Week | Change |
|---|---:|---:|---:|
| Total Spend | N/A | N/A | N/A |
| Impressions | N/A | N/A | N/A |
| Clicks | N/A | N/A | N/A |
| CTR | N/A | N/A | N/A |
| Conversions | N/A | N/A | N/A |
| CPA | N/A | N/A | N/A |
| ROAS | N/A | N/A | N/A |

These values are unavailable, not zero or estimated. The Dec. 7 first-party
dashboard also has no visitor, pageview, traffic-source, UTM, or verified
conversion-event data.

## By platform

| Platform | Spend | Impressions | Clicks | CTR | Conversions | CPA | ROAS | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Google Search / Display | N/A | N/A | N/A | N/A | N/A | N/A | N/A | Hold; connect export |
| Meta Facebook / Instagram | N/A | N/A | N/A | N/A | N/A | N/A | N/A | Hold; connect export |

## By campaign

No active campaign list or platform export was available. Top and bottom
performers cannot be identified. No campaigns were paused, boosted, edited, or
reallocated.

## Key insights

1. The blocking issue is measurement. GTM is present, but signup, watchlist,
   newsletter, search, and outbound seller-click events remain unverified; UTMs
   are not confirmed to persist.
2. Current product demand signals are directional only: the admin API shows 280
   users, 261 saved watchlist rows, and 8 active newsletter subscribers. These
   are product totals, not paid-attribution or audience-performance metrics.
3. A compliant cold-traffic message should lead with “find an event and see
   where to buy,” then match to `/dashboard` or a relevant event page.
4. `/onsales` is the best destination for onsale/presale intent. Venue pages
   are a good second test for seating and capacity research. Keep `/compare`
   out of the primary test until its current behavior and measurement are
   revalidated.

## Budget recommendation

**Do not activate spend until the launch gates pass.** After reporting and
attribution are connected, request approval for a controlled 7-day test:

- Google Search: **$10/day**, capped at **$70**.
- Meta retargeting: **$5/day only if** a consent-compliant, populated audience
  exists; otherwise spend **$0** on Meta.
- No automatic scaling. Review after 100 clicks or 3 days, whichever is later.

Do not set a target CPA from guesswork. Establish the first verified baseline,
then set a target with the account owner.

## New campaign / test

The proposed campaign is documented in
[`campaign-2026-12-07-event-discovery.md`](campaign-2026-12-07-event-discovery.md).
It is **not launched** because the workspace has no ad-account write access.

- Hypothesis: specific searches for event listings, onsale timing, venue
  details, or where-to-buy information will respond to factual discovery copy.
- Primary audience: US users with event, artist, team, venue, onsale, or
  presale intent.
- Primary destination: `/onsales` for sale-window intent; matching event pages
  where available; `/dashboard` as the broad fallback.
- Test variable: message angle only. Keep audience, destination, bid strategy,
  and budget fixed for the first read.
- Success gate: verified UTMs plus observable `search_submit` and
  `outbound_ticket_click`; judge CPA only after a reliable conversion event is
  defined.

## Creative refresh

Ten review-ready variations are in
[`creative-weekly-2026-12-07-full-refresh.md`](creative-weekly-2026-12-07-full-refresh.md):
five Google Search angles, three Meta combinations, and two display/social
concepts. They are drafts only and were not uploaded.

Testing rule: change one variable at a time. Run each variant for at least 3
days or 100 clicks before making a winner/loser decision, provided tracking is
working.

## Competitive ad intelligence

No advertiser-level Google Ads Transparency Center or Meta Ad Library export
was available in this run, so there is no verified finding about current
SeatGeek, StubHub, or Vivid Seats keyword bidding against TicketScan.

Directional signals found in public research:

- SeatGeek has visible brand/social creative and a “A Ticket for Every Fan” TV
  spot in third-party indexed results. This supports testing a broader
  “find your event” angle, but does not prove current paid-search activity.
- StubHub announced a 2026 World Cup campaign, “World Cup Cuts,” with a
  fan-access positioning. That campaign is event-specific and not a basis for
  a current TicketScan claim.
- Vivid Seats’ official press page describes partner-led brand campaigns and
  homepage takeovers. No current TicketScan-specific competitive ad was
  verified.

Sources reviewed: [Google Ads Transparency Center](https://adstransparency.google.com/?platform=SEARCH&region=US&safe=active),
[Meta Ad Library](https://www.facebook.com/ads/library/?country=US&ad_type=all),
[SeatGeek indexed social/TV results](https://www.facebook.com/SeatGeek/videos/allow-us-to-reintroduce-ourselves-today-were-thrilled-to-share-the-new-seatgeek/1428978484138632/),
[StubHub World Cup campaign announcement](https://www.businesswire.com/news/home/20260527267193/en/StubHub-Launches-Coast-to-Coast-Campaign-Celebrating-Fan-Access-Ahead-of-the-2026-World-Cup),
and [Vivid Seats brand campaign](https://www.vividseats.com/press/vivid-seats-new-brand-campaign).

## Handoffs

**To CRO:** verify mobile message match on `/onsales`, `/dashboard`, and one
venue page; expose landing-page views, signup, search, watchlist-save, and
outbound seller-click events; preserve first-touch and last-touch UTMs.

**To Analytics:** provide read-only Google Ads and Meta exports with campaign,
ad group/ad set, spend, impressions, clicks, conversions, value, CPA, ROAS,
CTR, and status for the next run.

**To Social:** no organic post should be boosted until post ID, reach, clicks,
and destination conversion data are available.

## Tomorrow’s first ads action

Connect read-only platform reporting and production conversion events, then
reconcile one clean reporting day against first-party signup and outbound seller
click records before activating the $10/day Google test.
