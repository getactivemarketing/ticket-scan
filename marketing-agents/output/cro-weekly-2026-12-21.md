# TicketScan CRO Weekly — 2026-12-21

## Executive summary

This is an implementation-grounded funnel audit, not a performance report. The
repository contains no usable funnel event export, and the handoff says GTM is
installed but the site does not currently push signup, watchlist-add, or
outbound-click events. Therefore every conversion rate below is marked **not
instrumented**, not estimated.

The highest-confidence conversion problems are:

1. The homepage sends its primary CTA to `/register`, while the product's first
   useful action is event search at `/dashboard`. This asks an unqualified
   visitor to create an account before seeing the core product.
2. The compare route is auth-gated even though the supplied funnel assumes
   Search → Compare → Signup. That makes the intended funnel impossible for a
   logged-out visitor.
3. A search result has a seller CTA and a tiny save icon, but no obvious event
   detail/compare path. The save prompt is helpful, but the card does not make
   the next step—review the event and seller link—explicit.
4. Registration is one form followed by a redirect to the dashboard. There is
   no first-action handoff, preserved search intent, preference capture, or
   empty-state prompt that continues the visitor's original task.
5. Newsletter signup is inline/card-based; no timed, exit-intent, or return-
   visitor popup was found in the frontend. Its current promise should remain
   about onsale/presale dates and guides, not price alerts.
6. The codebase still contains stale price, trend, target, and alert UI/copy in
   compare, watchlist, email, and marketing code. The 2026-10-01 product-status
   file overrides the weekly prompt: do not use those claims in CRO copy or
   experiments.

### Recommended order

| Priority | Change | Why now | Owner |
| --- | --- | --- | --- |
| P0 | Instrument the funnel and outbound seller clicks | No rate or drop-off claim can be validated today | Analytics |
| P0 | Make `/dashboard` the homepage's primary CTA; keep signup as a secondary save CTA | Lets visitors experience value before account creation | Product |
| P0 | Remove or disable price/alert/trend claims from public paths | Prevents a trust-damaging promise the product cannot fulfill | Product + Content |
| P1 | Preserve intent through signup and redirect to a first-action state | Converts signup into saved-event value instead of a blank dashboard | Growth |
| P1 | Make “Save event” explicit and add a post-save next step | Improves Search → Watchlist without requiring unsupported alerts | Product |
| P2 | Add one low-interruption onsale newsletter prompt | Captures non-account visitors with a truthful benefit | Lifecycle |

## Scope, evidence, and constraints

### Inspected

- `web/src/app/page.tsx`: homepage hero, how-it-works copy, newsletter, CTAs.
- `web/src/app/dashboard/page.tsx`: search form, empty state, result rendering.
- `web/src/app/compare/page.tsx`: auth gate, comparison UI, seller links.
- `web/src/components/EventCard.tsx`: event detail, buy CTA, save flow, signup prompt.
- `web/src/app/register/page.tsx` and `web/src/context/AuthContext.tsx`:
  registration and redirect behavior.
- `web/src/app/watchlist/page.tsx`: saved-event experience and empty state.
- `web/src/components/NewsletterSignup.tsx`: existing newsletter capture.
- `web/src/app/layout.tsx`: GTM and Vercel Analytics presence.
- `docs/HANDOFF.md` and `marketing-agents/PRODUCT-STATUS.md`: operational and
  public-claim constraints.

### What cannot be claimed this week

No page, popup, test, or onboarding copy in this document should promise price
tracking, price history, trend charts, target-price alerts, a buy/wait/hold
recommendation, or a notification when prices drop. The compare/price-based
funnel described in the weekly prompt is currently not a safe optimization
surface. The recommendations below use only event discovery, seller links,
onsale/presale information, venue guides, and saving events for later review.

## Funnel audit

### Funnel measurement status

| Stage | Current observable action | Conversion rate | Instrumentation needed |
| --- | --- | --- | --- |
| Visit → Search | Homepage CTA, browse links, dashboard search submit | Not instrumented | `homepage_cta_click`, `browse_click`, `search_submit` |
| Search → Event result | Search response with ≥1 event | Not instrumented | `search_success`, `search_zero_results`, latency/error fields |
| Event result → Seller | “Buy Tickets” / seller link click | Not instrumented | `seller_outbound_click` with event id, source, placement |
| Event result → Save | Watchlist add or unauthenticated sign-up prompt | Not instrumented | `save_event_click`, `save_auth_prompt_view`, `watchlist_add_success` |
| Visitor → Signup | Register page view and registration success | Not instrumented | `register_view`, `register_submit`, `register_success`, error code |
| Signup → First saved event | First watchlist add after account creation | Not instrumented | `first_save_after_signup`, elapsed seconds, source path |
| Saved event → Return | Return visit to watchlist/event/onsale page | Not instrumented | cohort-based `return_visit_1d/7d/30d` and `watchlist_view` |

### 1. Landing → Search

**Current experience.** The homepage hero says “Find it. Save it. Don’t miss
it.” but its primary button is “Get Started Free” → `/register`; search is not
the first click. “See How It Works” scrolls to a three-step explanation. The
homepage also has browse surfaces for venues, cities, categories, upcoming
events, and blog posts.

**Assessment.** Search initiation is likely being suppressed by premature
registration, but there is no data to quantify it. SEO landing pages and venue
guides have deep contextual links, but their search CTA consistency is not
measured. The homepage has a strong information architecture, but its hero
benefit is not as concrete as the actual first job: find a relevant event and
decide where to review tickets.

**Fix.** Primary hero CTA: `Find Events` → `/dashboard`. Secondary CTA:
`Save events for later` → `/register` or an anchored explanation. On the
dashboard, allow anonymous search and show the account requirement only when a
visitor chooses Save. Keep onsale/presale language in the hero only where it is
true and current.

**Rate:** not instrumented. **Primary KPI:** homepage CTA click → first search
submit. **Guardrail:** registration completion and seller outbound clicks.

### 2. Search → Compare / seller review

**Current experience.** `/dashboard` provides city, keyword, and date-range
search. It renders cards with event name, date/time, venue, city/state, an
optional API price range, “Buy Tickets,” and a save icon. A zero-result state
suggests changing the query or browsing ticket tips. The separate
`/compare` page redirects unauthenticated visitors to `/login` and still
contains price-comparison fields; it is not a reliable public conversion step
while the product-status issue is active.

**Assessment.** The search result is actionable for seller referral, but there
is no visible “Compare” path from an EventCard and no event-detail link on the
card. The small icon-only save control is discoverable mainly through its
tooltip/aria label. Search can dead-end when there are no results, when the API
fails, or when a result has missing price data and the card provides no
explanation.

**Fix.** Make the primary card CTA `View ticket options` or `Buy tickets` with
the seller name where available. Add a text button `Save event` beside it on
mobile and desktop, preserving the existing auth prompt. Add a truthful
secondary link to the event/venue guide when available. For zero results, add
one-click nearby alternatives: remove keyword, widen dates, browse city, and
view onsales.

**Rate:** not instrumented. **Primary KPI:** search success → seller outbound
click or save event. **Guardrail:** zero-result recovery click rate.

### 3. Compare → Signup

**Current experience.** The requested funnel assumes an open compare experience,
but `/compare` currently redirects logged-out users to `/login`. Search itself
does not require an account; saving an event does. The EventCard prompt says
“Create a free account to save this event and find it again later,” which is
truthful and appropriately scoped.

**Assessment.** The largest problem is a funnel mismatch: visitors cannot reach
the intended compare step without authentication, and the price/alert value
proposed in the prompt is not currently available. Do not A/B test a
price-alert signup promise. First decide whether compare is a supported public
feature after data recovery; until then, optimize around saved events and
onsale/venue information.

**Fix.** Keep seller review available without signup where possible. Gate only
the persistence action. Carry the visitor’s event id, query, and return path
through registration so success returns them to the event result or watchlist.

### 4. Signup → Watchlist

**Current experience.** Registration asks for email, password, and confirmation
password. On success it stores the JWT and redirects to `/dashboard`, losing
the context of the event that motivated signup. There is no Google/Apple login,
preference capture, progress indicator, or guided first action.

**Assessment.** This is the clearest post-signup drop-off risk. The user has
completed a high-friction action but is placed at a generic empty search state.
The watchlist page itself has a useful empty state and an `+ Add Events` CTA,
but the success redirect never points there or back to the saved event.

**Fix.** Preserve intent in a signed/validated return URL or short-lived local
state. After registration, show a one-screen “Your account is ready” state
with the original event and a single `Save event` action; on success, route to
`/watchlist`. If there is no original event, route to dashboard with the search
form focused and a three-line first-action guide.

### 5. Watchlist → Retention

**Current experience.** Watchlist messaging correctly says saved events are easy
to revisit and links back to search. It also contains price/trend/target UI
branches that are not safe to promote while tracking is down. No reliable
activity events or return-visit metrics are currently available. The handoff
also says drip email status is empty and existing drip copy promotes alerts.

**Assessment.** The durable value today is a personal event shelf plus seller
links, not automated monitoring. Retention should be built around event dates,
onsale/presale windows, saved-event revisits, venue guidance, and a truthful
newsletter. Existing alert-based retention cannot be evaluated or marketed.

**Fix.** Make each saved row useful without price data: event date, venue,
onsale/presale status when known, seller link, and a clear last-checked/source
label only if it reflects an actual current fetch. Remove stale “target met,”
trend, and alert language from public UI until the status file is cleared.

## A/B test specification

### A/B Test: Search-first homepage hero

**Status:** Recommended after event instrumentation; do not launch before
`search_submit` and `register_success` events exist.

**Page:** `/`

**Hypothesis:** If the primary homepage CTA sends visitors to the searchable
dashboard and makes account creation the save-event step, then first-search
initiation will increase by 15% relative to the current registration-first
hero, because visitors can experience the core value before committing to an
account. This is a directional hypothesis, not a forecast.

**Control:** Current homepage hero: “Get Started Free” → `/register`, with
“See How It Works” as the secondary CTA.

**Variant:** Primary “Find Events” → `/dashboard`; secondary “Save events for
later” → `/register`; supporting line: “Search events, check onsale details,
and save the ones you want to revisit.” Do not mention price alerts or price
history.

**Primary metric:** `search_submit / eligible homepage sessions`.

**Secondary metrics:** homepage CTA click-through, search success rate,
zero-result recovery click, registration completion, first saved event within
24 hours, seller outbound click-through, and 7-day return visit.

**Guardrails:** no increase in API errors, no decrease in seller outbound
clicks per session, no increase in duplicate registration errors, no misleading
claims in either arm.

**Sample size needed:** Use a two-proportion power calculation after a 7-day
baseline. Until baseline exists, do not hard-code a traffic number; a practical
launch gate is at least 100 eligible sessions per arm and 7 complete days,
then continue until the predeclared MDE/power calculation is met. Avoid calling
the winner on a small early sample.

**Duration:** Minimum 14 days after instrumentation, including one full
weekday/weekend cycle; extend if traffic is low or the traffic mix changes.

**Implementation:**

1. Add a deterministic experiment assignment stored in a first-party cookie.
2. Add `hero_variant_view` and `homepage_cta_click` dataLayer pushes.
3. Change only CTA destination/label and supporting copy; preserve layout and
   accessibility semantics.
4. Add `search_submit`, `search_success`, `register_success`,
   `watchlist_add_success`, and `seller_outbound_click` events.
5. Exclude staff/admin traffic and bot traffic where possible.
6. Analyze by new vs. returning visitor and by landing page, not just pooled
   totals.

**Decision rule:** Ship the variant only if it improves the primary metric with
   a predeclared confidence threshold and does not fail a guardrail. If it
   increases search but reduces seller clicks or saved events, keep the current
   funnel and test a more specific search handoff instead.

## Signup flow optimization spec

### Recommendation

Use a two-stage experience, not email-only registration and not a large
preference questionnaire. Stage one remains email + password + confirmation
because it matches the existing JWT backend and avoids introducing a social
auth dependency. Stage two is a contextual first action that preserves the
event/query the visitor came from.

Social login is a later experiment, not this week’s change: it adds provider
configuration, account-linking, privacy, and recovery work before the current
drop-off is measured. Email-only-first would create an incomplete-account state
without a demonstrated benefit.

### Proposed flow

1. Visitor searches anonymously.
2. Visitor clicks `Save event`.
3. Auth prompt explains the truthful value: “Create a free account to save this
   event and find its date, venue, and seller link again.”
4. Registration form shows `Step 1 of 2 · Create your account` and keeps the
   event name in a small context card.
5. Success goes to `Step 2 of 2 · Save your event`, not generic dashboard.
6. One click saves the event and routes to watchlist with a confirmation.
7. If the visitor skips, route to dashboard with the original search restored;
   never discard their intent silently.

### Wireframe description

```text
┌──────────────────────────────────────┐
│ TicketScan                 Step 1 of 2│
│ Save this event for later             │
│ [event name] · [date] · [venue]       │
│                                      │
│ Email                                │
│ [____________________________]        │
│ Password                             │
│ [____________________________]        │
│ Confirm password                     │
│ [____________________________]        │
│ [Create account]                     │
│ Already have an account? Sign in     │
└──────────────────────────────────────┘

After success:

┌──────────────────────────────────────┐
│ Account ready              Step 2 of 2│
│ Save [event name] to your watchlist  │
│ [Save event]       [Skip for now]    │
└──────────────────────────────────────┘
```

### Preference capture

Do not ask for sports/concert/theater, city, team, and venue preferences before
the first save. Those choices are optional enrichment, not the first job. After
the first save, offer a dismissible “Personalize your browse” panel with
category and city chips; persist only if the backend supports it.

### Success metrics

- Registration completion after save prompt.
- First saved event within 10 minutes and 24 hours.
- Median time from registration success to first saved event.
- Dashboard/search return rate within 7 days.
- Seller outbound click-through from watchlist.

## Popup and modal strategy

There is no evidence of an existing timed or exit-intent popup. The current
newsletter component is inline/card/footer, and `EventCard` has a contextual
save-auth dialog. Start with one popup only; multiple overlapping asks would
compete with search and seller actions.

| Surface | Trigger | Copy direction | Frequency | Mobile treatment | Success metric |
| --- | --- | --- | --- | --- | --- |
| Onsale newsletter prompt | After 2 page views or 45 seconds, only after the visitor has seen useful content and has not subscribed | **“Keep upcoming onsales in view”** / “Get onsale and presale dates plus venue guides in your inbox.” CTA `Subscribe`; dismiss `Not now` | Once per 30 days; suppress after subscribe/dismiss for 30 days | Bottom sheet, one email field, no forced focus | subscribe rate per eligible session |
| Save-auth dialog | On an unauthenticated `Save event` click | **“Save this event for later”** / “Create a free account to keep the event date, venue, and seller link together.” CTA `Sign up free`; dismiss `Maybe later` | Every intentional save click; no auto-open | Full-width bottom sheet with event name visible | signup start → success; save completion |
| Exit-intent | Do not ship this week | Avoid interrupting a search/seller decision; test only after newsletter baseline | N/A | Never use exit mouse detection on mobile | N/A |
| Return visitor | Do not ship as a change-of-state popup | Do not claim prices changed. A future truthful version can say “Pick up where you left off” and link to saved events/onsales after a real return-state feature exists | N/A | Inline card is preferable | watchlist/onsale return click |

Expected conversion rates are intentionally not forecast without baseline
traffic and exposure counts. Use the first 7–14 days to establish eligible
denominators; report conversion by trigger, device, new/returning status, and
dismissal history.

### Popup safeguards

- Never show the newsletter popup over the registration or save-auth dialog.
- Do not show it before a user can understand the page.
- Record `popup_eligible`, `popup_view`, `popup_submit`, and `popup_dismiss`.
- Respect reduced motion, keyboard escape, focus return, and screen-reader
  labels.
- Do not use exit copy such as “set a price alert” or “when prices drop.”

## Lightweight onboarding design

### Product-status adjustment

The requested four-step flow ends with a price alert. That step is not
available and must not be implemented or promised. The truthful onboarding
goal is: **from account creation to one saved event or a useful search in under
60 seconds.**

### Proposed flow

**Step 1 — Account ready.** Preserve and show the event/query that led to
signup. If there is context, skip category selection.

**Step 2 — Save or search.**

- With context: `Save [event]` as the single primary action.
- Without context: show the dashboard search form with city focused and three
  optional category chips: Sports, Concerts, Theater.

**Step 3 — Make it useful.** After save, show the watchlist row with event date,
venue, and seller link. Offer secondary links to the venue guide and onsales
page where relevant. Provide `Add another event` as the next action.

**Skip behavior.** Every step can be skipped. Skip routes to the next useful
screen, not a dead dashboard. Store a lightweight `onboarding_dismissed` flag;
do not repeatedly interrupt.

### Mobile-first screen sketch

```text
[2 of 3]  Save an event

Your event
The 1975 · Dec 28
Venue · City

[ Save event ]

Not ready? Search for another event
                         Skip
```

### Onboarding metrics

- `onboarding_start` → `onboarding_complete`.
- Time to first search and time to first save.
- Completion by entry source: homepage, SEO landing page, event card.
- 7-day watchlist revisit and seller outbound click.
- Skip rate by step and empty-state recovery rate.

## Copy needs → Content Agent (Agent 1)

1. Homepage hero copy centered on “find events, save what matters, and see
   onsale/presale dates,” with no price or alert promises.
2. One short “how to compare tickets responsibly” explainer using general
   advice only: compare all-in fees, check seller terms, and beware speculative
   listings.
3. Zero-results recovery copy with four truthful actions: broaden dates,
   remove keyword, browse the city, and check onsales.
4. Save-auth dialog and registration context copy for event date/venue/seller
   link persistence.
5. Newsletter value proposition about onsale/presale dates, venue guides, and
   ticket-buying tips.
6. Audit existing drip/email/social copy for price tracking, target prices,
   trend, savings statistics, and alert promises before reuse.

## Onboarding improvements → Growth Agent (Agent 8)

1. Define the first-session activation event as `first_saved_event`, not “first
   alert set.”
2. Segment new users by entry context: search result, venue guide, onsale page,
   and homepage.
3. Build a seven-day return loop around saved-event revisit, onsale dates,
   venue guide content, and additional event saves.
4. Test optional category/city preferences only after the first saved event.
5. Replace alert-based win-back concepts with a truthful “continue your event
   search” or “review saved events” message until product status changes.

## Measurement requirements → Analytics Agent (Agent 7)

Implement and validate these events in GTM/dataLayer before running the A/B
test:

```text
page_view { path, landing_source, is_returning }
homepage_cta_click { variant, destination }
search_submit { city_present, keyword_present, date_filter_present, source }
search_success { result_count, query_id }
search_zero_results { source }
save_event_click { event_id, placement, authenticated }
save_auth_prompt_view { event_id, placement }
register_view { source_path, event_id? }
register_submit { source_path, event_id? }
register_success { source_path, event_id? }
watchlist_add_success { event_id, elapsed_from_signup_ms? }
watchlist_view { item_count }
seller_outbound_click { event_id, seller, placement }
newsletter_popup_view { trigger, device }
newsletter_submit { source, trigger, device }
newsletter_dismiss { trigger, device }
onboarding_step_view { step }
onboarding_step_complete { step }
onboarding_skip { step }
```

Create a funnel dashboard with cohorts by landing page, new/returning status,
device, and authenticated state. Use “eligible exposure” as the denominator
for popups and experiment arms. Do not use admin database totals as conversion
rates.

## Implementation handoff

### Product/engineering

1. Add event instrumentation and validate it in preview/debug mode.
2. Change the homepage primary CTA to dashboard/search-first.
3. Preserve event/query intent through registration.
4. Make Save event a text-labeled primary secondary action on EventCard.
5. Audit and remove/disable stale public price-alert/trend/target UI and copy.
6. Add zero-result recovery links and a post-save success state.

### Definition of ready for the homepage test

- Both variants render without hydration or accessibility regressions.
- Search, registration, watchlist-add, and seller-click events appear once per
  user action with the required parameters.
- Product-status review confirms no false price/alert promise exists in either
  arm.
- At least seven days of baseline data are available before selecting sample
  size and declaring a winner.

## Limitations

This report does not contain observed conversion rates, churn counts, popup
conversion rates, or statistical test results because those datasets were not
available and the current handoff explicitly says conversion tracking is not
implemented. It is a prioritized CRO plan grounded in the current code and
operational truth, not evidence that a particular change has already improved
conversion.
