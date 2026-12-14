# Campaign Test Proposal — Event Finder Search — 2026-12-14

**Status:** Not launched. Draft for account-owner approval.

## Hypothesis

People searching for a specific concert, game, or show will click a neutral
event-finder message that promises clearer event details and seller paths. The
message should outperform venue-research copy for signup intent because it
matches a nearer-term search task.

## Audience and targeting

- **Platform:** Google Search
- **Audience:** US users with active event-ticket search intent
- **Keywords:** phrase/exact groups for `find concert tickets`, `sports events
  near me`, `[event] tickets`, `[venue] events`, and `when do [event] tickets
  go on sale` after a real search-terms review
- **Negative keywords:** free, jobs, careers, seating chart printable, DIY,
  template, tutorial, lyrics, resale law, and unrelated entertainment queries;
  refine only from actual search terms
- **Meta:** do not launch in this test; no usable audience or pixel evidence is
  available

## Creative

Use the five event-finder Google variants in
[creative-weekly-2026-12-14-full-refresh.md](./creative-weekly-2026-12-14-full-refresh.md).
Keep headline and description tests isolated: one angle per ad group, same
landing page, same keyword set.

## Landing page

`https://www.ticketscan.io/dashboard`

Required before launch: mobile anonymous search, event-detail navigation,
seller-link behavior, UTM persistence, and verified conversion events. Do not
use `/onsale` until its 404 is fixed.

## Budget and duration

- Proposed budget: $15/day
- Proposed duration: 7 days
- Proposed ceiling: $105
- No spend is authorized by this document.

## Success criteria

- Primary: completed signup CPA ≤ $8 after at least 100 clicks or 7 days,
  whichever is later.
- Secondary: qualified search submit rate and outbound-ticket click rate, both
  measured with verified events.
- Stop condition: pause if the landing page fails QA, events do not fire, or
  CPA exceeds 3× the proposed threshold for three consecutive days after
  sufficient volume.
- ROAS: not evaluated until revenue/affiliate attribution is available.
