# Stadium venues — design

Written 2026-09-04. A sibling of the team-pages work, not part of it: team pages needed a home
venue and there were none, which is how this started.

## Goal

Add every NFL stadium and every college-football stadium belonging to a seeded program to
`venues`, at the same depth as the 25 guides already there.

## Why

All 25 existing venue guides are arenas, plus Wrigley Field. There is no NFL or college stadium
among them, so the two leagues that team pages prerender are exactly the two whose pages render
with no venue panel, no capacity, no seating guide link and no city link. In season a schedule
carries such a page. Out of season nothing does, and the team-pages spec forbids an empty shell.

## Scope

- All 30 NFL stadiums (32 teams; the Giants and Jets share MetLife, the Rams and Chargers share
  SoFi).
- One stadium per college-football program in the committed roster seed — expected 60–80.
- Full guides: description, keywords, FAQs and a tiered section map, matching the existing 25.

## Non-goals

- **Neutral-site and bowl venues** beyond those that are already a program's home.
- **Arena backfill.** The NBA/NHL/MLB gaps in `venues` are a separate question.
- **Editorial voice work** on the existing 25.

## The three things that make this more than data entry

### 1. The backend gates venue queries on a hardcoded map

`/api/public/events?venue=<slug>` validates the slug against `venueIds` in `index.js` — 25
entries mapping our slug to a **Ticketmaster venue id**. An unknown slug is rejected. The venue
page then does `if (!response.ok) return []`.

So adding a stadium to `venues` alone produces a page that renders completely and lists no
events, with no error anywhere. One hundred such pages is the same invisible failure the
team-pages spec is built to avoid, at four times the scale.

Every stadium therefore needs its Ticketmaster venue id resolved and added to `venueIds`, and a
wrong id is worse than a missing one: it shows another building's events. Resolution follows the
discipline already established for attractions — query by name and city, filter, and **omit
rather than guess**. A stadium that resolves no venue id is not added to `venues` at all.

### 2. The Ticketmaster daily budget does not have room at the current window

Venue pages revalidate hourly. The site's worst case today is ~1,920 calls/day against a
5,000/day limit, and team pages add ~1,000 for ~2,900. One hundred more venue pages at an hourly
window adds ~2,400, for ~5,300 — over the limit.

Venue pages move to a six-hour window, the same one the combo and team pages use. At 125 venues
that is ~500/day, slightly *less* than the 600 the 25 hourly pages cost today, and the total
lands near 2,800. Six-hour staleness on an onsale date is what combo pages already accept.

### 3. Every key added to `venues` publishes a page

`/venues/[slug]` prerenders `Object.keys(venues)` and the sitemap emits an entry per key at
priority 0.8. This is ~100 new indexed pages, and they are near-identical in shape — the scaled
content risk the team-pages spec names. The same two rules bind here:

1. Every page carries facts specific to that stadium — real capacity, real section ranges, real
   home teams, the actual schedule.
2. Facts are verified against a source, never written from memory. A stadium we cannot verify is
   omitted rather than guessed at.

## Architecture

### Files

`Venue` and `VenueSection` move to `src/data/venue-types.ts`; `venues.ts` re-exports both so
every existing `import { Venue } from '@/data/venues'` keeps working.

Stadiums live in `src/data/stadiums/`, one file per batch, composed by `stadiums/index.ts`.
`venues.ts` spreads that into the exported `venues` record. Batch files exist so authoring can be
parallelised without contention; they are ordinary source afterwards.

### Section modelling

Wrigley Field is the precedent: named zones, not an exhaustive numbered list. A football stadium
gets 8–14 zones across `lower`, `club`, `upper` and `suite`, each naming its real section range —
"Lower Sideline 110-125", not "Lower Bowl". `floor` is not used; there is no floor at a football
game, and `tierPricing` labels it "Floor/Courtside".

`VenuePriceDisplay` renders the reference point as `venue.type === 'arena' ? 'Court' : 'Stage'`,
which reads wrong on a football stadium. It gains a stadium case: "Field".

### Verification

- A test asserting every venue — arena and stadium — has a non-empty name, city, state, a
  capacity above zero, at least four sections, and a slug matching its key, with no duplicate
  slugs across the composed record.
- A test asserting every stadium in `venues` has an entry in the backend `venueIds` map, and the
  reverse. This is the check that would have caught the invisible failure.
- A smoke check sampling resolved venue ids against the deployed API, asserting the events
  returned actually name that venue.

## Risks

- **A wrong Ticketmaster venue id is invisible**, exactly as a wrong attraction id is. Mitigated
  by omit-rather-than-guess and by the smoke check.
- **Capacity drift.** Stadium capacities change with renovations. They are point-in-time facts
  and will go stale; the guides say what they were verified against.
- **College tail quality.** Verification is easy for the 100k-seat programs and thinner for the
  tail. A program whose stadium cannot be verified keeps its team page and loses only the venue
  panel.
- **Build time.** ~100 more prerendered pages, each making one API call, against a feed with a
  5 req/s spike arrest.
