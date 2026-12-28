# Analytics Handoff — CRO Funnel Instrumentation — 2026-12-28

## Why this is blocking

GTM and Vercel Analytics are loaded, but the frontend currently has no usable
funnel event pushes. Do not publish conversion rates until these events are
validated in GTM preview and a baseline has accumulated.

## Required events

`homepage_cta_click`, `search_submit`, `search_success`, `search_zero_results`,
`search_error`, `save_click`, `save_auth_prompt_view`, `register_view`,
`register_success`, `register_error`, `watchlist_add_success`,
`seller_outbound_click`, `watchlist_view`, `saved_event_open`,
`newsletter_success`, `popup_view`, `popup_cta_click`, `popup_dismiss`.

## Required fields

- route and placement;
- new/returning state where available;
- experiment variant;
- event id for event actions;
- seller/source for outbound actions;
- result count and non-sensitive query/session id for search;
- first-save boolean and elapsed time from signup for activation.

Never send email addresses, passwords, JWTs, raw search terms, or other
personally identifying values.

## Reporting

Create a weekly funnel table with counts and rates for:

```text
eligible visit
→ search submit
→ search success
→ seller outbound OR save click
→ register success
→ first saved event
→ watchlist return at 1/7/30 days
```

Break out homepage, SEO landing page, blog, venue, and direct traffic. Report
zero-result and API-error rates separately so product failures are not mistaken
for CRO drop-off.
