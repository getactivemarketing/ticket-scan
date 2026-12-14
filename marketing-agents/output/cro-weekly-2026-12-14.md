# CRO Weekly Audit — 2026-12-14

## Executive summary

TicketScan's strongest valid conversion loop is:

```text
discover an event → inspect date/venue/seller details → save it → revisit before buying
```

The funnel cannot currently produce defensible conversion rates. GTM loads, but
the app does not push first-party success events for search, event detail views,
signup, watchlist saves, newsletter subscriptions, onsale clicks, or outbound
seller clicks. Any numeric funnel rate would be invented.

The highest-confidence drop-off is the anonymous-save path. A visitor can search
and find an event, but clicking the watchlist control opens a signup overlay and
the registration flow redirects to a generic dashboard. The event context is not
preserved, so the user has to remember and repeat the search. That is the first
conversion problem to fix.

The most important safety finding is copy/product mismatch. Public and legacy
surfaces still reference price comparison, price history, trends, and alerts even
though those capabilities are unavailable. CRO experiments should not optimize
those promises. The product should first converge on event discovery, seller
availability, venue guidance, and onsale/presale dates.

## Evidence and measurement limits

| Stage | Current evidence | Finding | Confidence |
|---|---|---|---|
| Visit → Search | Homepage links to registration; nav exposes Search; dashboard has a usable city/keyword/date form. No `search_submit` event exists. | Search intent is observable only in server/API logs, not in a funnel dashboard. Homepage makes account creation the primary hero CTA before search. | High |
| Search → Event action | `EventCard` shows event name, date/time, venue, city, optional source price range, seller link, and a save control. No event-detail or outbound-click event exists. | Cards are actionable, but the inspection path is weak and intent is invisible. | High |
| Compare → Signup | The compare route and metadata still frame the product around comparing listings/prices; the route has stale public expectations. | Do not use this as the primary acquisition or experiment surface until copy and behavior match current capabilities. | High |
| Signup → Watchlist | Registration asks for email, password, and confirmation, then redirects to `/dashboard`. No onboarding or saved-event handoff exists. | The clearest product-owned drop-off. Registration breaks the user's original intent. | High |
| Watchlist → Return | Watchlist stores event/date/venue/city and seller links. No retention or return-session event exists. | Valid retention job is event organization and onsale/date revisiting, not price monitoring. | High |

### Analytics blocker

Before reporting conversion rates, add and reconcile these events:

`search_submit`, `search_results_loaded`, `event_detail_view`, `signup_start`,
`signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`,
`outbound_seller_click`, `onboarding_started`, `onboarding_step_completed`, and
`onboarding_skipped`.

Send event IDs, event types, seller names, page paths, and UTM fields. Do not
send email addresses, JWTs, target prices, or raw API responses. Reconcile a
controlled test cohort against backend rows before publishing rates.

## Funnel audit

### 1. Landing → Search

Strengths:

- The homepage explains the valid product job: find events, save them, and use
  onsale/presale information.
- The navigation exposes Search, Events, Onsales, Venues, Teams, and Blog.
- SEO pages and venue guides create relevant entry points beyond the homepage.

Friction:

- The homepage hero's main CTA is `Get Started Free`, which sends a new visitor
  to registration before they have experienced search.
- The homepage's right-side watchlist mockup demonstrates a logged-in state but
  does not show the faster first action: searching for an event.
- The hero paragraph and the How It Works section still contain stale platform
  and comparison language in places; copy should be reviewed against the product
  status file before any acquisition test.
- There is no way to rank landing pages by search initiation because the event is
  not recorded.

Recommendation: instrument first, then test a primary `Search Events` CTA against
the current registration-first CTA. Preserve registration as the secondary CTA.

### 2. Search → Compare / Event action

Strengths:

- Dashboard search accepts city, keyword, start date, and end date.
- Empty results provide guidance rather than a blank dead end.
- Event cards show the information needed to decide whether an event is relevant:
  name, date/time, venue, city/state, seller link, and save action.

Friction:

- The strongest card action is an external `Buy Tickets` link. There is no clear
  `View event details` step for users who want to inspect the event before leaving.
- The anonymous save action opens a modal but `/register` does not receive the
  event ID or return path.
- Search result count, event detail views, save attempts, and outbound seller
  clicks are not measured.
- A visible price-range row may appear when an upstream event happens to include
  it. It should not be used as a promise or ranking signal while price data is
  unreliable.

Recommendation: make event details the deliberate middle step, preserve event
context through registration, and measure the three actions separately:
`event_detail_view`, `watchlist_add`, and `outbound_seller_click`.

### 3. Compare → Signup

This is currently a safety and clarity problem, not an optimization opportunity.
The compare surface still uses price-oriented framing and legacy price UI exists
in the codebase. Since current product status says price comparison/history and
alerts are unavailable, do one of the following before sending acquisition
traffic there:

1. Reframe the page around event matching, seller availability, date/venue
   details, and outbound links; or
2. Temporarily remove it from primary navigation and acquisition campaigns until
   the route is accurate.

Do not test “show all prices immediately” versus “signup to see prices.” That test
would optimize a false promise.

### 4. Signup → Watchlist

Current path:

```text
anonymous save → overlay → /register → email + password + confirmation
  → JWT → /dashboard → blank search form
```

The user has already declared intent by trying to save a specific event. The
current flow discards that intent after account creation. The registration form
also has no progress cue, no event summary, and no explicit explanation of what
the account unlocks beyond the heading.

Recommendation:

```text
anonymous save → /register?returnTo=/dashboard&eventId=…
  → account created → save the pending event
  → confirmation card → watchlist or event page
```

The first-run experience should be skippable, mobile-first, and oriented around
one saved event. It should not ask the user to set a price alert.

### 5. Watchlist → Return

The watchlist has a valid repeat-use job: keep event date, venue context, and
seller links together so the user can revisit them. The empty state already
explains the three-step behavior, but it can be more useful by:

- adding a `Resume your last search` link when search context exists;
- making each saved event title open its event detail page;
- surfacing the next onsale/presale date when available;
- labeling seller links with the destination and an external-link indicator;
- measuring `watchlist_view`, `saved_event_open`, and `outbound_seller_click`.

Remove or quarantine target-price, trend, alert, and price-history treatments
from this flow. They create expectation debt and make an otherwise useful list
look broken.

## Prioritized fixes

| Priority | Fix | Owner | Why now |
|---|---|---|---|
| P0 | Remove or quarantine retired price, target, trend, and alert UI/copy from public flows. | Product + Frontend | Prevents false expectations and invalid tests. |
| P0 | Add the typed first-party funnel event contract and reconcile it with backend rows. | Analytics + Frontend | Rates are unknowable without this. |
| P1 | Preserve event ID and return path through registration. | Frontend | Converts high-intent anonymous saves into recoverable signup sessions. |
| P1 | Add a 2–3 step first-run flow focused on saving one event. | Growth + Frontend | Reduces the post-signup blank-dashboard drop-off. |
| P1 | Add `View event details` and clearer seller-link labeling to cards. | Frontend | Gives users a safe inspection step before leaving the site. |
| P2 | Add UTM first-touch persistence and weekly funnel aggregates. | Analytics | Enables landing-page and campaign comparisons. |
| P2 | Reframe newsletter copy around onsale/presale dates, venue guides, and ticket-buying tips. | Content + Frontend | Keeps the promise aligned with current capabilities. |

## A/B test recommendation

The first experiment should target the highest-confidence product-owned drop-off:
preserving the pending event through signup and confirming the first save. The
ready-to-implement specification is in `cro-ab-test-2026-12-14.md`.

Do not run a pricing, trend, alert, or urgency-badge experiment until those
features are operational and the product-status guardrail is removed.

## Deliverable index

- [A/B test specification](cro-ab-test-2026-12-14.md)
- [Signup flow optimization](cro-signup-flow-2026-12-14.md)
- [Popup and modal strategy](cro-popup-strategy-2026-12-14.md)
- [Onboarding flow design](cro-onboarding-flow-2026-12-14.md)
- [Cross-agent handoffs and copy needs](cro-handoffs-2026-12-14.md)
