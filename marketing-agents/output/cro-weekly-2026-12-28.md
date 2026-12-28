# TicketScan CRO Weekly — 2026-12-28

## Executive summary

This is an implementation-grounded audit, not a performance report. GTM and
Vercel Analytics are present, but the frontend does not push the funnel events
needed to calculate Visit → Search → Signup → Watchlist → Retain conversion.
The repository therefore contains no defensible page-level conversion rates.

The highest-confidence issues are:

1. The homepage primary CTA sends a new visitor to `/register` before they can
   try event search. The core product action is available at `/dashboard`.
2. `/compare` redirects logged-out visitors to `/login`, so the requested
   Search → Compare → Signup path cannot happen for a new visitor.
3. Event cards have a clear seller link but a small icon-only save control and
   no obvious event-detail/compare route. Saving is explained only after the
   visitor clicks the icon.
4. Registration redirects to a generic dashboard and loses the event or query
   that motivated signup. There is no first-action handoff or onboarding.
5. The watchlist has a useful empty state, but stale target/trend/price-alert
   branches remain in code and must not be used in customer-facing copy while
   price tracking is down.
6. No timed, exit-intent, or return-visitor popup was found. Newsletter
   capture exists as an inline/card component.

### Recommended order

| Priority | Fix | Owner |
| --- | --- | --- |
| P0 | Instrument the funnel and seller outbound clicks | Analytics |
| P0 | Make homepage primary CTA search-first | Product |
| P0 | Remove or hide stale price, trend, target, and alert claims | Product + Content |
| P1 | Preserve search/event intent through registration | Growth |
| P1 | Replace icon-only save action with explicit `Save event` copy | Product |
| P1 | Add a short post-signup first-action state | Growth |
| P2 | Add one low-interruption onsale/venue-guide newsletter prompt | Lifecycle |

## Scope and evidence

Inspected: homepage, dashboard, compare, register, login, watchlist,
EventCard, NewsletterSignup, Navbar, AuthContext, API client, root analytics
layout, handoff, product-status file, and recent CRO/growth handoffs.

Observed facts:

- `/` primary CTA is `Get Started Free` → `/register`.
- `/dashboard` lets visitors search by city, keyword, and date range without
  an account; the account prompt appears when an unauthenticated visitor tries
  to save an event.
- `/compare` redirects if `!user` before the search UI is usable.
- Registration requires email, password, and confirmation password, then
  routes to `/dashboard`.
- The EventCard has `Buy Tickets` plus an icon-only save button. Its signup
  prompt truthfully says the account is for saving and finding the event later.
- The watchlist empty state already gives a three-step Search → Save → revisit
  path, but its third step says “Get notified the moment it drops,” which is not
  a safe claim under current product status.
- GTM and Vercel Analytics load, but no `dataLayer.push` funnel events were
  found. The handoff confirms signup, watchlist-add, and outbound-click events
  are not currently available.

## Funnel audit

| Stage | Current experience | Rate | Main drop-off risk | Required event |
| --- | --- | --- | --- | --- |
| Visit → Search | Homepage browse links and hero CTA; search lives at `/dashboard` | Not instrumented | Account asked before product trial | `homepage_cta_click`, `search_submit` |
| Search → Result | Dashboard search with six-card skeleton and zero-result state | Not instrumented | API/no-result dead ends | `search_success`, `search_zero_results`, `search_error` |
| Result → Seller | `Buy Tickets` on EventCard; seller links in compare | Not instrumented | No seller/outbound attribution | `seller_outbound_click` |
| Result → Save | Icon-only save; signup prompt for logged-out users | Not instrumented | Low discoverability; context loss | `save_click`, `save_auth_prompt_view` |
| Signup → Success | Three-field form, JWT, redirect to dashboard | Not instrumented | Intent lost after signup | `register_view`, `register_success`, `register_error` |
| Signup → First saved event | No guided handoff | Not instrumented | New user sees generic search state | `first_save_after_signup` |
| Saved event → Return | Watchlist has dates, venue, seller details, and return-to-search CTA | Not instrumented | No dated revisit or activity measurement | `watchlist_view`, `saved_event_open` |

### Visit → Search

The homepage headline is memorable, but “Get Started Free” frames signup as the
first job. Change the primary action to `Find Events` → `/dashboard`. Keep a
secondary save-oriented action for visitors who already have intent. On SEO
landing pages, add a consistent search CTA and preserve the source page in the
event payload for measurement.

Primary KPI: homepage CTA click → first search submit. Guardrails: registration
completion, seller outbound click, and zero-result rate.

### Search → Compare / seller review

The dashboard is the strongest current activation surface because it allows a
visitor to search before creating an account. The result card includes date,
time, venue, city/state, optional source price range, and a seller link. It does
not expose a text `Save event` label or an event-detail/compare path.

Recommendation: use `View ticket options` or `Buy tickets` as the primary action
with the seller/source named when known, and add a text `Save event` button that
opens the current signup prompt when necessary. For zero results, provide
one-click recovery: clear keyword, widen dates, browse city, and view onsales.

Do not optimize this step around price alerts, price history, trend badges, or
buy/wait calls. Those are unavailable and excluded by product status.

### Compare → Signup

The requested funnel is structurally blocked today: compare is authenticated
before search, and the page still contains stale price-centric copy and fields.
The first decision is product correctness, not signup copy. Until comparison is
verified as a supported public experience, keep the primary funnel on search →
seller review/save. If compare is reopened later, let visitors browse current
seller/event details before gating persistence, and pass event/query context to
registration.

### Signup → Watchlist

The form has no social login, preference capture, progress indicator, or intent
preservation. These are not the first fixes. Keep the existing email/password
contract, preserve the originating query/event in short-lived client state or a
validated return URL, and send the new account to a contextual “save this
event” step. If there is no originating event, focus the dashboard search form.

### Watchlist → Retention

The defensible retention loop is: saved event → onsale/presale timing → venue
guide → seller link → revisit. It is not automated price monitoring. Make each
row useful with event date, venue, onsale/presale status where available,
venue-guide link, and seller link. Remove or hide target, trend, “target met,”
and alert language until the product-status file is cleared.

## Data and instrumentation plan

Add a small, privacy-safe event vocabulary through the existing GTM data layer:

```text
page_view { path, landing_source }
homepage_cta_click { variant, destination }
search_submit { city_present, keyword_present, date_filter_present }
search_success { result_count, query_id }
search_zero_results { query_id }
save_click { event_id, placement, logged_in }
save_auth_prompt_view { event_id, placement }
register_view { source_path }
register_success { source_path }
watchlist_add_success { event_id, first_save }
seller_outbound_click { event_id, seller, placement }
watchlist_view { item_count }
saved_event_open { event_id, source }
```

Do not send email addresses, passwords, raw search terms, or token values.
Create a query/session identifier without including personally identifying
content. Exclude admin/staff traffic where possible.

## Prioritized backlog

### P0 — measurement and trust

- Add the events above and validate them in GTM preview.
- Hide stale public price/alert/trend UI and rewrite any remaining copy.
- Add an API/error state that tells users when a search cannot be completed,
  rather than silently presenting an empty result.

### P1 — activation

- Test a search-first homepage CTA.
- Replace icon-only save with `Save event` text on all card breakpoints.
- Preserve event/query intent through signup.
- Add first-save confirmation with a next action: `View watchlist` or
  `Browse venue guide`.

### P2 — retention and lifecycle

- Add a saved-event digest only for truthful onsale/presale and guide content.
- Add one newsletter prompt on high-intent pages with frequency capping.
- Cohort retention by first saved event and seller outbound click once data is
  available.

## Deliverable handoffs

- Copy requests: `cro-weekly-2026-12-28--copy-needs.md`
- Growth onboarding handoff: `cro-weekly-2026-12-28--onboarding-handoff.md`
- Analytics measurement request: `cro-weekly-2026-12-28--analytics-handoff.md`
- Test spec: `cro-weekly-2026-12-28--abtest-spec.md`
- Signup spec: `cro-weekly-2026-12-28--signup-flow.md`
- Popup strategy: `cro-weekly-2026-12-28--popup-strategy.md`
- Onboarding design: `cro-weekly-2026-12-28--onboarding-flow.md`
