# Paid Ads Weekly Report — Week of December 14, 2026

## Executive status

**Paid delivery is on hold. No campaign was launched or edited.** There is no
connected Google Ads or Meta Ads account, spend export, campaign report,
search-terms report, approved budget, or attributable conversion feed in this
workspace. The “new campaign” below is a launch-ready test package pending
account access, landing-page QA, instrumentation, and explicit budget approval.

The product-status guardrail is applied throughout: no ad claims about price
tracking, price history, price-drop alerts, target prices, buy/wait calls,
savings statistics, or TicketScan price data.

## Summary

| Metric | This Week | Last Week | Change |
|---|---:|---:|---:|
| Total Spend | N/A — no platform export | N/A | N/A |
| Impressions | N/A | N/A | N/A |
| Clicks | N/A | N/A | N/A |
| CTR | N/A | N/A | N/A |
| Conversions | N/A — events unverified | N/A | N/A |
| CPA | N/A | N/A | N/A |
| ROAS | N/A — revenue attribution unavailable | N/A | N/A |

### Platform and campaign breakdown

| Platform / campaign | Spend | Impressions | Clicks | CTR | Conversions | CPA | ROAS | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Google Search — all campaigns | N/A | N/A | N/A | N/A | N/A | N/A | N/A | Hold; connect read-only reporting |
| Google Display — all campaigns | N/A | N/A | N/A | N/A | N/A | N/A | N/A | Hold; no retargeting audience evidence |
| Meta — all campaigns | N/A | N/A | N/A | N/A | N/A | N/A | N/A | Hold; connect Ads Manager export |
| Proposed event-finder test | Not launched | — | — | — | — | — | — | QA + approval required |

## What the available evidence says

1. The deployed admin dashboard recorded 0 signups, 0 watchlist additions,
   and 0 newsletter subscriptions in the latest 24-hour window. This is not
   paid-attributed data and is too sparse for optimization.
2. UTM capture/persistence and explicit signup, watchlist, newsletter, and
   outbound-ticket events remain absent or unverified.
3. `/onsale` returned HTTP 404 on the December 14 live check. It must not be a
   paid destination until restored and rechecked.
4. `/dashboard` is the preferred first paid destination after mobile QA for
   anonymous event search and seller-link behavior. Keep `/compare` out of the
   primary test until its behavior and measurement are revalidated.
5. Current first-party interest signals are directional only: the admin
   report lists Harry Styles, Ariana Grande, and NBA Finals event rows among
   the most-saved items, with only two watchlist rows per listed event row.

## Key insights

### What worked

No paid winner can be named. The most defensible message territory is event
discovery, onsale/presale timing, and venue homework because those are live,
understandable product surfaces and align with current organic/social work.

### What did not work

The operating system is not ready for paid optimization: platform delivery,
attribution, UTM persistence, and several conversion events are unavailable.
Sending traffic now would make CPA, ROAS, and landing-page conclusions
unreliable. The `/onsale` 404 also makes the obvious timing destination unsafe.

### Optimization opportunities

- Restore `/onsale` or remove it from all ads.
- Add first-party UTM persistence and typed conversion events.
- Start with one high-intent Google Search test to limit diagnostic noise.
- Separate event-finder intent from venue-guide research intent.
- Use an outbound-ticket click as a secondary funnel event, not as a proxy for
  a completed purchase.

## Budget recommendation

**Do not spend this week.** First complete the launch gates below.

If the owner approves a controlled test after the gates pass:

- Google Search: proposed **$15/day for 7 days**, one event-finder campaign,
  phrase/exact match only.
- Meta: **$0/day initially**; add retargeting only after a usable audience and
  verified pixel events exist.
- Proposed test ceiling: **$105 total**, requiring explicit approval.
- Proposed decision rule: evaluate after 7 days or 100 clicks, whichever is
  later; treat CPA ≤ $8 for a completed signup as an initial test threshold,
  not a historical benchmark. Require a valid downstream event before scaling.
- ROAS remains unavailable until revenue/affiliate attribution is connected.

## Launch gates

- [ ] Google Ads and Meta read-only reporting access connected.
- [ ] Daily budget and target CPA approved by owner.
- [ ] `/dashboard` passes mobile anonymous search and outbound seller-link QA.
- [ ] `/onsale` returns HTTP 200 with current event data, or is excluded.
- [ ] `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` persist.
- [ ] `search_submit`, `signup_complete`, `newsletter_success`, and
  `outbound_ticket_click` fire in GTM Preview / GA4 DebugView.
- [ ] Ads and landing page use only supported product claims.

## Competitive ad intelligence

The available public tools support advertiser-level inspection, but this run
did not produce a verifiable competitor creative/spend export for SeatGeek,
StubHub, or Vivid Seats. Do not treat the absence of a result as proof that a
competitor is not advertising.

- **Google:** use the [Google Ads Transparency Center](https://adstransparency.google.com/) to search each advertiser or website and filter by region/date. Google describes it as a searchable hub for ads served by verified advertisers.
- **Meta:** use the [Meta Ad Library](https://www.facebook.com/ads/library/) for active ads and advertiser-level creative review. The public library does not provide a complete non-political spend report for this use case.
- **Observed messaging gap:** large marketplaces can own “inventory,” “trust,”
  and “purchase protection” language. TicketScan should counter with a
  narrower, defensible promise: find the event, see where to buy, check sale
  timing, and review venue context before leaving for checkout.
- **Seasonal signal:** StubHub’s official newsroom currently emphasizes early
  event planning and ticket-scam awareness, which supports a planning/trust
  angle rather than an unsupported savings angle. See its
  [2026 newsroom](https://newsroom.stubhub.com/2026/) and
  [holiday planning article](https://newsroom.stubhub.com/2026/11/05/holiday-event-planning-booking-entertainment-early/).

## Handoffs

- **CRO:** [paid-ads-handoff-2026-12-14.md](./cro/paid-ads-handoff-2026-12-14.md)
- **Analytics:** [paid-ads-analytics-handoff-2026-12-14.md](./analytics/paid-ads-analytics-handoff-2026-12-14.md)
- **Social:** reuse only approved, live-surface event-finder and venue-guide
  angles; no paid boost until attribution is verified.

## Tomorrow’s first ads action

Connect read-only Google Ads and Meta reporting, then run the launch-gate
checklist before approving any spend.
