# Paid Ads Weekly Report — Week of 2026-12-21

**Prepared:** 2026-12-28  
**Status:** Measurement hold; no paid campaign was launched or changed.

## Summary

| Metric | This week | Last week | Change |
|---|---:|---:|---:|
| Total spend | N/A | N/A | N/A |
| Impressions | N/A | N/A | N/A |
| Clicks | N/A | N/A | N/A |
| CTR | N/A | N/A | N/A |
| Conversions | N/A | N/A | N/A |
| CPA | N/A | N/A | N/A |
| ROAS | N/A | N/A | N/A |

No authenticated Google Ads or Meta Ads account feed, export, or write
connection is present in the workspace. The site also has no verified paid
UTM attribution or explicit conversion events for signup, watchlist add,
newsletter subscription, search, or outbound seller click. These metrics are
therefore not measurable; missing data is not zero performance.

## By campaign

No campaign-level rows were available. Top and worst performers cannot be
determined. No pause, boost, bid, audience, or budget action was taken.

## By platform

| Platform | Delivery | Measurement | Action |
|---|---|---|---|
| Google Search | Not verifiable | No account export or search-terms report | Hold; launch only after gates below |
| Google Display | Not verifiable | No account export or audience data | Do not activate |
| Meta | Not verifiable | No account export, pixel evidence, or usable retargeting audience | Do not activate |

## Key insights

1. The immediate constraint is measurement, not copy. A campaign cannot be
   judged against CPA or ROAS until platform data, UTM persistence, and
   first-party conversion events are connected.
2. The safest first test is high-intent Google Search for event discovery,
   routed to `/dashboard`, because the supported product promise is finding
   events, onsale/presale timing, venue information, and seller links.
3. Venue-guide traffic should be a separate intent group. It should not share
   an event-search CPA target because the user task and conversion path differ.
4. `/onsales` returned HTTP 200 in the 2026-12-28 spot check, but reachability
   alone does not verify feed freshness, dates, or links. It remains gated from
   paid activation until those are checked.

## Budget recommendation

Keep paid spend at **$0 until measurement and landing-page gates pass**. After
approval and QA, run the proposed Google Search test at **$10/day for 7 days
(maximum $70)**. Do not activate Meta in this cycle: there is no verified pixel,
audience, or conversion signal. Do not scale from admin totals, organic
activity, or watchlist-item counts.

## CRO handoff

Before traffic is bought, verify on mobile and desktop:

- anonymous search on `/dashboard`;
- event-detail navigation and current event dates;
- Ticketmaster and TicketNetwork outbound links;
- persistence of `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content`;
- typed events for `search_submit`, `signup_complete`,
  `newsletter_success`, and `outbound_ticket_click`.

Do not use `/compare` as the first paid destination. Do not use the World Cup
page without checking its post-tournament framing and current links.

## Competitive ad intelligence

### Google

- Google’s Ads Transparency Center lists SeatGeek by domain and showed
  approximately 70K archived ads at the time of the 2026-12-26 crawl. This is
  an archive count, not spend, impressions, or proof of current delivery.
  [SeatGeek in Google Ads Transparency Center](https://adstransparency.google.com/?domain=seatgeek.com)
- Google says the center includes verified ads served across Search, Play,
  Maps, Shopping, and YouTube for one year, but it does not expose the paid
  account metrics needed to infer performance.
  [Google Ads Transparency Center FAQ](https://adstransparency.google.com/faq?hl=en&question=1&region=US)

### Meta

- Meta’s official Ad Library is the correct source for current commercial
  Facebook/Instagram creative and supports searches by page or term. It does
  not substitute for TicketScan’s own account export or conversion data.
  [Meta Ad Library help](https://www.facebook.com/business/help/2405092116183307)
- Public third-party captures are directional only: StubHub examples lean on
  broad event selection, event-specific creative, and “Shop now”; a Vivid Seats
  capture used event-specific “on sale”/deal hooks and a buyer-guarantee
  headline. These are competitor angles to test against, not claims to copy or
  evidence of efficiency.

### Counter-position for TicketScan

Do not compete on unsupported discounts, guarantees, or live price intelligence.
Position TicketScan around the earlier research job: find the event, confirm
onsale/presale timing, understand the venue, and follow a seller link with the
all-in total checked at checkout.

## Decisions and blockers

- **New campaign:** proposed only; not launched. See
  `output/ads/campaign-2026-12-28-event-discovery.md`.
- **Creative refresh:** delivered as review-only copy. See
  `output/ads/creative-refresh-2026-12-28.md`.
- **No spend authorized:** this report does not create ad-platform changes or
  budget approval.
- **Owner action:** connect read-only Google/Meta reporting and wire/verify
  conversion events before requesting a launch.

## Tomorrow’s first ads action

Check for a platform export and confirm the four conversion events in GTM or
the analytics destination. If either is still absent, keep the campaign in
review-only status.
