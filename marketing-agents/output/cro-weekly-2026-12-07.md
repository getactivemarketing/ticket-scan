# CRO Weekly Audit — 2026-12-07

## Executive summary

TicketScan has a coherent discovery proposition: search events, review event and seller details, save events, and use venue/onsale guides. The funnel cannot currently produce trustworthy conversion rates because GTM loads but the app does not push first-party success events for search, signup, watchlist add, newsletter subscribe, or outbound seller clicks.

The highest-confidence CRO opportunity is the first-session transition after registration. Registration redirects directly to `/dashboard`, where the user sees a blank search form and no guided next action. The recommended test is a short post-signup path that helps a user save one event, then lands them on a useful watchlist state.

The second priority is claim hygiene. The live source still contains retired price/trend/target-price surfaces in compare, watchlist, admin, and legacy components. Those surfaces create expectation debt and can make a user abandon the product when the promised value is unavailable.

## Evidence and measurement limits

| Funnel stage | Current evidence | CRO conclusion |
|---|---|---|
| Visit → Search | Homepage has “Get Started Free” and “See How It Works”; nav exposes Search Events. No search event is recorded. | Instrument before ranking landing pages. Test homepage search CTA against registration-first CTA only after baseline exists. |
| Search → Event action | Dashboard search is usable; EventCard shows date, venue, city, optional source range, seller link, and watchlist action. No result-click or seller-click event is recorded. | The card has the needed decision fields, but outbound intent is invisible. Add event-level telemetry. |
| Compare → Signup | `/compare` redirects anonymous users to `/login`; the compare surface still contains retired price language. | Treat this as a product-safety issue before optimization. Do not drive traffic to the route until its public copy and behavior match the operating product. |
| Signup → Watchlist | Registration requires email, password, and confirmation; success redirects to `/dashboard`; no onboarding or preserved event intent is present. | Most actionable product-owned drop-off. Preserve the event context and ask for one first save. |
| Watchlist → Return | Watchlist can revisit saved events, dates, and seller links. No retention or return-session events are recorded. | Position watchlist as an organizer, not price monitoring. Measure 7-day return and event-detail clicks after instrumentation. |

No numeric conversion rate, drop-off percentage, or landing-page ranking is reported this week. The prior tracking audit confirms GTM installation but missing conversion events and UTM persistence.

## Funnel findings

### 1. Landing → Search

Strengths:

- Homepage has a clear event/venue/onsale positioning line and a prominent CTA.
- Unauthenticated nav includes Search, Events, Onsales, Venues, Teams, Blog, Login, and Sign Up.
- SEO entry pages include search and save-oriented CTAs.

Friction:

- The homepage primary CTA sends a new visitor to registration before they have searched.
- The homepage hero mockup says “Your Watchlist,” which demonstrates a logged-in outcome but does not show the quickest path to it.
- There is no measured `search_submit` event, so high- and low-performing entry pages cannot be identified.

Priority fix: add first-party events, then test a homepage “Search Events” primary CTA with registration as the secondary action. Keep the current SEO and venue-guide entry points intact until data shows otherwise.

### 2. Search → Event action

Strengths:

- Dashboard supports city, keyword, start date, and end date.
- Empty results provide alternative guidance instead of a dead end.
- Event cards surface date/time, venue, city/state, a seller link, and save-to-watchlist.

Friction:

- The result card has no explicit “View event details” path; the strongest action is an outbound “Buy Tickets” link.
- The anonymous save action opens an in-card overlay and then sends the user to registration without preserving the event in the URL.
- Search result count and card actions are not measured.

Priority fix: preserve `event_id` and return path through registration, then measure `watchlist_add`, `event_detail_view`, and `outbound_seller_click`.

### 3. Compare → Signup

This stage is not a safe optimization target while the compare route still contains price-comparison and price-range language that the product-status file says is unavailable. The page should be either temporarily reframed around event/listing availability and seller details or excluded from acquisition experiments until corrected.

### 4. Signup → Watchlist

Current path:

```text
/register → email + password + confirmation → JWT → /dashboard → blank search form
```

The user must remember the event they wanted, repeat the search, and discover the save action. That is avoidable friction. The form itself is conventional and has inline validation, but no progress cue, benefit list, password guidance, or return-to-event context.

Recommended path:

```text
/register?returnTo=/dashboard&eventId=…
  → account created
  → “Find your first event” onboarding
  → first event saved
  → watchlist confirmation with date and seller link
```

### 5. Watchlist → Retention

The watchlist has a real repeat-use job: keep selected events, dates, venue context, and seller links together. The current empty state does explain how to begin. It should be strengthened with a recent search return path and a clear explanation that saved events are for easy revisiting.

Do not use price-change, target-price, price-history, or “we will tell you when it drops” retention messaging. The valid retention loop is: new event discovered → saved → onsale/presale date remembered → details or seller link revisited.

## Prioritized fixes

| Priority | Fix | Owner | Why now |
|---|---|---|---|
| P0 | Remove/quarantine retired price, target, trend, and alert UI/copy from public flows. | Product + frontend | Prevents false expectations and invalid CRO tests. |
| P0 | Add typed events: `search_submit`, `signup_complete`, `watchlist_add`, `event_detail_view`, `newsletter_subscribe`, `onsale_cta_click`, `outbound_seller_click`. | Analytics + frontend | Without this, no funnel rate is knowable. |
| P1 | Preserve event and return context through registration. | Frontend | Converts save intent into a recoverable post-signup action. |
| P1 | Add 2–3 step first-session onboarding focused on one saved event. | Growth + frontend | Directly addresses the largest observable friction. |
| P1 | Add a details link and clearer seller-link labeling to EventCard. | Frontend | Gives users a non-destructive inspection step before leaving the site. |
| P2 | Add UTM first-touch persistence and daily funnel aggregates. | Analytics | Enables landing-page and campaign comparisons. |
| P2 | Replace “Get Alerts” newsletter CTA with onsale/presale-and-guides language. | Content + frontend | Keeps the promise aligned with current capabilities. |

## Analytics acceptance criteria

Before reporting conversion rates, Analytics should confirm:

1. Every event fires only after the corresponding success state.
2. Event IDs and seller names are sent, but never email addresses, JWTs, target prices, or raw API payloads.
3. Search, signup, watchlist, newsletter, and outbound totals reconcile with backend rows for a controlled test cohort.
4. UTM source/medium/campaign are captured without sensitive data.
5. A seven-day dashboard distinguishes unique visitors, sessions, searches, event views, signups, saved events, newsletter subscriptions, and seller clicks.

## Handoffs

- Content Agent: use the copy brief in `cro-handoffs-2026-12-07.md`; prioritize event discovery, onsale/presale timing, venue guidance, and fee-checking education.
- Growth Agent: implement the first-save onboarding and empty-watchlist return path from `onboarding-flow-2026-12-07.md`.
- Analytics Agent: implement and validate the event contract before declaring a winner in the A/B test.
