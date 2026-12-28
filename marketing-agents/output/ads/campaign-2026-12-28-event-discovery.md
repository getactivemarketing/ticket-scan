# Campaign Proposal — Event Discovery Search — 2026-12-28

**Status:** Review-only; not launched. No spend is authorized by this file.

## Hypothesis

Users searching for a concert, game, or show will respond to a neutral
event-discovery message that helps them find the event, understand the timing,
and reach a seller. This should be a cleaner first paid test than a broad
platform-comparison promise while current product-status restrictions remain.

## Audience and targeting

- **Platform:** Google Search only.
- **Location:** United States, initially.
- **Ad groups:** `event discovery`, `onsale/presale timing`, and `venue guide`.
- **Keyword candidates:** `find concert tickets`, `concert tickets [city]`,
  `sports tickets [city]`, `[venue] events`, `ticket presale dates`, and
  `where to buy [event] tickets`.
- **Match types:** start with phrase and exact; expand only from the actual
  search-terms report.
- **Negative candidates:** `free`, `jobs`, `careers`, `lyrics`, `template`,
  `printable seating chart`, `DIY`, and `tutorial`. Apply only after checking
  the actual query and at the narrowest relevant ad-group scope.
- **Meta:** no activation this cycle. No verified pixel or populated audience
  is available.

## Landing page

`https://www.ticketscan.io/dashboard`

Required before launch: anonymous mobile search, event-detail navigation,
current date rendering, Ticketmaster/TicketNetwork outbound-link QA, UTM
persistence, and verified conversion events. Keep `/compare` out of the first
test. Use `/onsales` only after current content and links are verified.

## Budget and duration

- **Proposed daily budget:** $10
- **Proposed duration:** 7 days
- **Maximum proposed spend:** $70
- **Approval:** required from the account owner before activation

## Success criteria

- Primary: completed signup CPA ≤ $8 after at least 100 clicks or 7 days,
  whichever is later, using verified paid attribution.
- Secondary: search-submit rate and outbound-seller-click rate, both with
  working denominators and UTMs.
- Stop condition: pause if the destination fails QA, events do not fire, or
  CPA exceeds 3× the threshold for three consecutive days after sufficient
  volume.
- ROAS: not evaluated until revenue/affiliate attribution is available.

## Launch checklist

- [ ] Read-only Google Ads export connected.
- [ ] UTM parameters persist through signup and outbound seller click.
- [ ] `search_submit`, `signup_complete`, `newsletter_success`, and
  `outbound_ticket_click` verified in the analytics destination.
- [ ] `/dashboard` tested anonymously on mobile and desktop.
- [ ] Account owner approves the $70 maximum.
- [ ] Search terms reviewed after the first 24 hours.

