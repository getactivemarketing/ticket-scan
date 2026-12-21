# Stadium Venues Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add every NFL stadium and every FBS college-football stadium to `venues`, at the depth of the 25 guides already there, with a resolved Ticketmaster venue id for each so the pages actually list events.

**Architecture:** The `Venue` type moves to its own module so a new `src/data/stadiums/` package can be authored in parallel batch files without contention, then composed into the existing `venues` record. A resolver script maps each venue slug to a Ticketmaster venue id and commits the result as JSON that the backend reads, replacing the 25-entry map hardcoded in `index.js`. Stadium content is researched and cited, never recalled.

**Tech Stack:** Next.js 16 App Router, React 19, TypeScript, Tailwind v4, Node 24 (`node --test`, native TypeScript type stripping, no new dependencies).

**Spec:** `docs/superpowers/specs/2026-09-04-stadium-venues-design.md`

## Global Constraints

- **No new npm dependencies.** `CLAUDE.md` forbids frameworks or major dependencies without discussion. Tests use `node --test`; Node 24 imports `.ts` data files directly via type stripping, so tests assert against real data rather than parsing source text.
- **All npm commands run from `web/`** unless stated. Paths in **Files:** blocks are relative to the repo root.
- **Never guess a Ticketmaster venue id.** A wrong id does not error — the page renders and lists another building's events. Candidates are filtered by name and city and a venue with no confident match is **omitted from the map**, never guessed.
- **Never write a stadium fact from memory.** Capacity, section ranges, city, state and home teams are researched against a citable source. A stadium that cannot be verified is omitted rather than approximated. Every batch report names its sources.
- **Every key added to `venues` publishes a page.** `/venues/[slug]` prerenders `Object.keys(venues)` and the sitemap emits an entry at priority 0.8. Thin entries are not free.
- **`floor` is not a football tier.** `tierPricing` labels it "Floor/Courtside". Stadium sections use `lower`, `club`, `upper` and `suite` only.
- **Two venue slugs in `index.js` are deliberately stale** — `footprint-center` and `wells-fargo-center` — because the published URLs must keep working after the buildings were renamed. Any regeneration of the id map must preserve them.
- **Ticketmaster allows 5,000 calls/day.** Venue pages move from a 1-hour to a 6-hour window in Task 3; do not restore the shorter one.
- **`npm run check:design` must pass** before every commit.

---

### Task 1: Split the Venue type, scaffold the stadium package, and assert the invariants

The type split exists so batch files can be authored in parallel without every one of them importing from a 4,000-line data file, and so no import cycle forms. The test is written first because it is the gate every later batch passes through.

**Files:**
- Create: `web/src/data/venue-types.ts`
- Create: `web/src/data/stadiums/index.ts`
- Create: `web/src/lib/venues.test.mjs`
- Modify: `web/src/data/venues.ts`

**Interfaces:**
- Consumes: nothing.
- Produces:
  - `venue-types.ts` exports `interface VenueSection` and `interface Venue`
  - `stadiums/index.ts` exports `stadiums: Record<string, Venue>`
  - `venues.ts` continues to export `venues`, `Venue`, `VenueSection`, `getVenueBySlug`, `findVenue`, `getAllVenues`, `tierPricing` — every existing import keeps working

- [ ] **Step 1: Write the failing test**

Create `web/src/lib/venues.test.mjs`:

```js
import { test } from 'node:test';
import assert from 'node:assert/strict';

// Node 24 strips types on import, so this asserts against the real data
// rather than a regex over the source. Relative path: `@/` is a Next alias
// the test runner does not resolve.
const { venues } = await import('../data/venues.ts');
const { stadiums, batches } = await import('../data/stadiums/index.ts');

const TIERS = new Set(['floor', 'lower', 'club', 'upper', 'suite']);

test('every venue key matches its own id', () => {
  for (const [key, v] of Object.entries(venues)) {
    assert.equal(v.id, key, `venue "${key}" has id "${v.id}"`);
  }
});

test('every venue carries the facts its page renders', () => {
  for (const [key, v] of Object.entries(venues)) {
    assert.ok(v.name && v.name.trim(), `${key}: no name`);
    assert.ok(v.city && v.city.trim(), `${key}: no city`);
    assert.ok(v.state && v.state.trim(), `${key}: no state`);
    assert.ok(Number.isInteger(v.capacity) && v.capacity > 0, `${key}: bad capacity`);
    assert.ok(['arena', 'stadium', 'theater'].includes(v.type), `${key}: bad type`);
  }
});

test('every venue has a usable section map', () => {
  for (const [key, v] of Object.entries(venues)) {
    assert.ok(Array.isArray(v.sections) && v.sections.length >= 4, `${key}: under 4 sections`);
    for (const s of v.sections) {
      assert.ok(s.name && s.name.trim(), `${key}: unnamed section`);
      assert.ok(TIERS.has(s.tier), `${key}: section "${s.name}" has tier "${s.tier}"`);
    }
  }
});

test('stadiums compose into venues without collisions', () => {
  for (const key of Object.keys(stadiums)) {
    assert.ok(venues[key], `stadium "${key}" is missing from the composed venues record`);
  }
});

test('no two batches define the same slug', () => {
  // The composed record CANNOT reveal this: object keys are unique by
  // construction, so a collision between two batch files is silently resolved
  // by the spread, keeping the last one and deleting the other school's
  // stadium. Several FBS programs really do share a stadium name — Nebraska,
  // Illinois, Clemson, Indiana and Kansas all play at a "Memorial Stadium" —
  // so this is near-certain, not theoretical. Comparing the batches pairwise
  // is the only way to see it.
  const seen = new Map();
  for (const [batchName, record] of Object.entries(batches)) {
    for (const slug of Object.keys(record)) {
      const prior = seen.get(slug);
      assert.ok(
        !prior,
        `slug "${slug}" is defined in both ${prior} and ${batchName} — one silently overwrites the other`,
      );
      seen.set(slug, batchName);
    }
  }
});

test('football stadiums do not use the floor tier', () => {
  // tierPricing labels `floor` "Floor/Courtside". There is no floor at a
  // football game, and the label would render as a price tier on the page.
  for (const [key, v] of Object.entries(stadiums)) {
    for (const s of v.sections) {
      assert.notEqual(s.tier, 'floor', `${key}: section "${s.name}" uses the floor tier`);
    }
  }
});
```

- [ ] **Step 2: Run the test to verify it fails**

Run from `web/`: `npm test`
Expected: FAIL — `Cannot find module '../data/stadiums/index.ts'`.

- [ ] **Step 3: Create the type module**

Create `web/src/data/venue-types.ts` by moving the two interfaces out of `venues.ts` **unchanged** — do not add, remove or rename a field:

```ts
// Shared venue shape. Split out of venues.ts so src/data/stadiums/* can import
// the type without importing the 25-entry arena record, and so composing
// stadiums back into `venues` forms no import cycle.

export interface VenueSection {
  name: string;
  tier: 'floor' | 'lower' | 'club' | 'upper' | 'suite';
  rows?: string;
}

export interface Venue {
  id: string;
  name: string;
  city: string;
  state: string;
  // Override for city slug when it doesn't match `city.toLowerCase().replace(/\s+/g, '-')` (e.g. Washington → washington-dc).
  citySlug?: string;
  capacity: number;
  type: 'arena' | 'stadium' | 'theater';
  sections: VenueSection[];
  homeTeams?: string[];
  description?: string;
  keywords?: string[];
  faqs?: { question: string; answer: string }[];
}
```

- [ ] **Step 4: Create the stadium package**

Create `web/src/data/stadiums/index.ts`:

```ts
// Football stadiums, split into batch files purely so they can be authored
// and reviewed independently. Composed into `venues` by ../venues.ts.
import type { Venue } from '../venue-types';

// Registered by batch so a test can compare them pairwise. The composed record
// cannot show a collision: object keys are unique, so two batches defining the
// same slug silently lose one of them.
export const batches: Record<string, Record<string, Venue>> = {};

export const stadiums: Record<string, Venue> = Object.assign({}, ...Object.values(batches));
```

Later tasks register batch modules in `batches`; `stadiums` composes itself from that. Keep the
registrations alphabetical.

- [ ] **Step 5: Rewire venues.ts**

In `web/src/data/venues.ts`:

1. Delete the two interface declarations (they now live in `venue-types.ts`).
2. Add at the top, below the existing header comment:

```ts
import type { Venue, VenueSection } from './venue-types';
import { stadiums } from './stadiums';

// Re-exported so every existing `import { Venue } from '@/data/venues'` keeps
// working. Do not remove: the type is imported from here across the app.
export type { Venue, VenueSection };
```

3. Rename the existing record literal from `venues` to `arenaVenues` and mark it non-exported, then compose:

```ts
const arenaVenues: Record<string, Venue> = {
  // ... the existing 25 entries, unchanged ...
};

export const venues: Record<string, Venue> = { ...arenaVenues, ...stadiums };
```

Leave `getVenueBySlug`, `findVenue`, `getAllVenues` and `tierPricing` exactly as they are — they read `venues` and keep working.

- [ ] **Step 6: Run the tests and the type check**

Run from `web/`: `npm test`
Expected: PASS, 29 tests (24 existing + 5 new).

Run: `npx tsc --noEmit`
Expected: clean.

Run: `npm run check:design`
Expected: pass, 21 invariants.

- [ ] **Step 7: Commit**

```bash
git add web/src/data/venue-types.ts web/src/data/stadiums/index.ts web/src/data/venues.ts web/src/lib/venues.test.mjs
git commit -m "Split the Venue type and scaffold the stadium package

Stadium guides are authored in parallel batch files, so the shared type
moves out of the 800-line arena record and the batches compose back in.
The integrity test is the gate each batch passes: real capacities, real
tiers, no floor tier on a football stadium.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

### Task 2: Resolve Ticketmaster venue ids, and let the backend read them

Without this the stadium pages render completely and list nothing, because `/api/public/events?venue=<slug>` rejects any slug outside the 25-entry map in `index.js` and the page swallows the failure with `if (!response.ok) return []`.

**Files:**
- Create: `web/src/lib/venue-resolve.mjs`
- Create: `web/src/lib/venue-resolve.test.mjs`
- Create: `web/scripts/build-venue-ids.mjs`
- Create: `data/venue-ids.json`
- Modify: `index.js` (the `venueIds` block, around line 1918-1950)
- Modify: `web/package.json` (add `build:venue-ids`)

**Interfaces:**
- Consumes: `venues` from `web/src/data/venues.ts`.
- Produces:
  - `pickVenue(candidates, { name, city, state }) => candidate | null`
  - `data/venue-ids.json` shaped `{ builtAt, counts: { resolved, unresolved }, ids: { [slug]: tmVenueId } }`

- [ ] **Step 1: Write the failing test**

Create `web/src/lib/venue-resolve.test.mjs`:

```js
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { pickVenue, normalizeVenueName } from './venue-resolve.mjs';

const v = (name, city, state, upcoming, id) => ({
  id,
  name,
  city: { name: city },
  state: { stateCode: state },
  upcomingEvents: { _total: upcoming },
});

test('requires the city to match, not just the name', () => {
  // Real hazard: many stadiums share a name fragment across states.
  const candidates = [
    v('Memorial Stadium', 'Lincoln', 'NE', 8, 'NEBRASKA'),
    v('Memorial Stadium', 'Champaign', 'IL', 6, 'ILLINOIS'),
  ];
  assert.equal(pickVenue(candidates, { name: 'Memorial Stadium', city: 'Champaign', state: 'IL' }).id, 'ILLINOIS');
});

test('prefers the busier candidate when city and name both match', () => {
  const candidates = [
    v('Rose Bowl Stadium', 'Pasadena', 'CA', 1, 'THIN'),
    v('Rose Bowl', 'Pasadena', 'CA', 12, 'FULL'),
  ];
  assert.equal(pickVenue(candidates, { name: 'Rose Bowl', city: 'Pasadena', state: 'CA' }).id, 'FULL');
});

test('returns null rather than guessing', () => {
  assert.equal(pickVenue([v('Some Arena', 'Boston', 'MA', 9, 'X')], { name: 'Kyle Field', city: 'College Station', state: 'TX' }), null);
  assert.equal(pickVenue([], { name: 'Kyle Field', city: 'College Station', state: 'TX' }), null);
  assert.equal(pickVenue(null, { name: 'Kyle Field', city: 'College Station', state: 'TX' }), null);
});

test('tolerates malformed candidates without throwing', () => {
  const candidates = [{}, { name: 'No city' }, { name: 'Kyle Field', city: {} }, v('Kyle Field', 'College Station', 'TX', 7, 'GOOD')];
  assert.equal(pickVenue(candidates, { name: 'Kyle Field', city: 'College Station', state: 'TX' }).id, 'GOOD');
});

test('normalizeVenueName drops the noise words that block a match', () => {
  assert.equal(normalizeVenueName('Rose Bowl Stadium'), 'rose bowl');
  assert.equal(normalizeVenueName('AT&T Stadium'), 'at&t');
  assert.equal(normalizeVenueName('  Kyle   Field  '), 'kyle');
});

test('ties break deterministically', () => {
  const candidates = [
    v('Kyle Field', 'College Station', 'TX', 5, 'BBB'),
    v('Kyle Field', 'College Station', 'TX', 5, 'AAA'),
  ];
  assert.equal(pickVenue(candidates, { name: 'Kyle Field', city: 'College Station', state: 'TX' }).id, 'AAA');
});
```

- [ ] **Step 2: Run the test to verify it fails**

Run from `web/`: `npm test`
Expected: FAIL — `Cannot find module './venue-resolve.mjs'`.

- [ ] **Step 3: Write the resolver**

Create `web/src/lib/venue-resolve.mjs`:

```js
// Picks the right Ticketmaster venue for one of our venue slugs.
//
// Same invisible failure as the attraction resolver: a wrong venue id does
// not error, it just fills the page with another building's events. Stadium
// names repeat heavily across the country — there are two Memorial Stadiums
// in the Big Ten alone — so the city is a hard requirement, not a tiebreak.
//
// No imports, by design: runs under `node --test` with no loader.

// Deliberately does NOT strip "memorial": "Memorial Stadium" would normalize to
// the empty string, and an empty name resolves to null for every candidate.
const NOISE = /\b(stadium|field|arena|center|centre|park|coliseum|dome)\b/g;

/** Strips the words that differ between our name and Ticketmaster's. */
export function normalizeVenueName(name) {
  return String(name ?? '')
    .toLowerCase()
    .replace(NOISE, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

const upcoming = (c) => (c && c.upcomingEvents && Number(c.upcomingEvents._total)) || 0;
const cityOf = (c) => (c && c.city && typeof c.city.name === 'string' ? c.city.name.toLowerCase() : '');
const stateOf = (c) => (c && c.state && typeof c.state.stateCode === 'string' ? c.state.stateCode.toUpperCase() : '');

/**
 * Returns the best Ticketmaster venue for `want`, or null when none qualifies.
 * Never falls back to "the first result".
 */
export function pickVenue(candidates, want) {
  if (!Array.isArray(candidates) || !want) return null;
  const wantName = normalizeVenueName(want.name);
  const wantCity = String(want.city ?? '').toLowerCase();
  const wantState = String(want.state ?? '').toUpperCase();
  if (!wantName || !wantCity) return null;

  const qualified = candidates.filter((c) => {
    if (cityOf(c) !== wantCity) return false;
    if (wantState && stateOf(c) && stateOf(c) !== wantState) return false;
    const got = normalizeVenueName(c && c.name);
    if (!got) return false;
    return got === wantName || got.includes(wantName) || wantName.includes(got);
  });
  if (!qualified.length) return null;

  qualified.sort((a, b) => upcoming(b) - upcoming(a) || String(a.id).localeCompare(String(b.id)));
  return qualified[0];
}
```

- [ ] **Step 4: Run the tests to verify they pass**

Run from `web/`: `npm test`
Expected: PASS, 35 tests (29 + 6 new).

- [ ] **Step 5: Write the builder**

Create `web/scripts/build-venue-ids.mjs`:

```js
// Resolves every venue slug to a Ticketmaster venue id and commits the result.
//
// Scheduled, never run at build time — the same rule as the other indexes. On
// any failure the previous map is left exactly as it was: a stale id points at
// a building that mostly still hosts the same events, a missing one empties a
// page with no error at all.
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { pickVenue } from '../src/lib/venue-resolve.mjs';

const KEY = process.env.TICKETMASTER_API_KEY;
if (!KEY) {
  console.error('TICKETMASTER_API_KEY is required.');
  process.exit(1);
}

// Repo root `data/` does not exist yet — this script creates it.
const OUT = new URL('../../data/venue-ids.json', import.meta.url);
mkdirSync(dirname(fileURLToPath(OUT)), { recursive: true });
const { venues } = await import('../src/data/venues.ts');

// Buildings that were renamed after their URL was published. The slug must keep
// working, so the id is pinned by hand and never re-resolved from the name.
const PINNED = {
  'footprint-center': 'KovZpZAE617A',
  'wells-fargo-center': 'KovZ917AiMF',
};

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function fetchCandidates(name, state) {
  for (let attempt = 0; attempt < 4; attempt += 1) {
    const url =
      `https://app.ticketmaster.com/discovery/v2/venues.json?apikey=${KEY}` +
      `&keyword=${encodeURIComponent(name)}&countryCode=US&size=50` +
      (state ? `&stateCode=${encodeURIComponent(state)}` : '');
    const res = await fetch(url);
    if (res.ok) {
      const json = await res.json();
      return (json._embedded && json._embedded.venues) || [];
    }
    if (res.status < 500 && res.status !== 429) throw new Error(`HTTP ${res.status} for ${name}`);
    await sleep(500 * 2 ** attempt + Math.random() * 250);
  }
  throw new Error(`giving up on ${name}`);
}

const out = { builtAt: new Date().toISOString(), counts: { resolved: 0, unresolved: 0 }, ids: {} };
const unresolved = [];

for (const [slug, v] of Object.entries(venues)) {
  if (PINNED[slug]) {
    out.ids[slug] = PINNED[slug];
    out.counts.resolved += 1;
    continue;
  }
  const picked = pickVenue(await fetchCandidates(v.name, v.state), {
    name: v.name,
    city: v.city,
    state: v.state,
  });
  if (picked) {
    out.ids[slug] = picked.id;
    out.counts.resolved += 1;
  } else {
    unresolved.push(`${slug} (${v.name}, ${v.city} ${v.state})`);
    out.counts.unresolved += 1;
  }
  await sleep(250);
}

if (out.counts.resolved === 0) throw new Error('resolved zero venues; refusing to write an empty map');

writeFileSync(OUT, `${JSON.stringify(out, null, 2)}\n`);
console.log(`Resolved ${out.counts.resolved}, unresolved ${out.counts.unresolved}`);
if (unresolved.length) console.log(`Unresolved:\n  ${unresolved.join('\n  ')}`);
```

- [ ] **Step 6: Add the npm script and run it**

In `web/package.json` `"scripts"`, after `"build:teams"`:

```json
    "build:venue-ids": "node scripts/build-venue-ids.mjs",
```

Run from `web/`:

```bash
TICKETMASTER_API_KEY=$(grep -hoE "TICKETMASTER[A-Z_]*=.*" ../.env | head -1 | cut -d= -f2 | tr -d '"'"'"' ') npm run build:venue-ids
```

Then confirm the 25 pre-existing venues resolved to the **same ids already in `index.js`**:

```bash
node -e "
const fs=require('fs');
const map=JSON.parse(fs.readFileSync('../data/venue-ids.json','utf8')).ids;
const src=fs.readFileSync('../index.js','utf8');
const cur=[...src.matchAll(/^      '([a-z0-9-]+)': '([A-Za-z0-9_]+)',?\$/gm)].reduce((a,m)=>(a[m[1]]=m[2],a),{});
let bad=0;
for (const [slug,id] of Object.entries(cur)) {
  if (!map[slug]) { console.log('MISSING', slug); bad++; }
  else if (map[slug] !== id) { console.log('CHANGED', slug, id, '->', map[slug]); bad++; }
}
console.log(bad ? \`\${bad} disagreement(s) — investigate before committing\` : 'all 25 existing ids reproduced exactly');
"
```

**Any `CHANGED` line is a defect, not a surprise to accept**: the resolver disagreed with a hand-verified id. Report it and stop rather than committing.

Two traps in that comparison, both found the hard way:

- The regex above also matches the `cityNames` block in `index.js`, which has the same
  `'slug': 'Value',` shape. Isolate the comparison to the `venueIds` block or you will get ~19
  spurious `MISSING` lines for city slugs.
- `fetchCandidates` hardcodes `countryCode=US`, which structurally cannot resolve a non-US venue.
  `scotiabank-arena` (Toronto) is the one such venue in the existing 25 and is pinned for that
  reason — a *different* reason from the two renamed buildings, so keep the comments distinct.
  Every incoming football stadium is US, so this does not block; the real fix is to stop
  hardcoding the country.

- [ ] **Step 7: Let the backend read the map**

In `index.js`, replace the inline `const venueIds = {...}` object (keeping the comment block above it) with a read of the committed file, falling back to nothing rather than to a stale literal:

```js
    // Resolved by web/scripts/build-venue-ids.mjs and committed. Read here so a
    // venue added to the frontend data cannot silently 400 this endpoint.
    //
    // NOTE: two slugs are deliberately stale, because the published URL must
    // keep working after the building was renamed:
    //   footprint-center   -> Mortgage Matchup Center (renamed Oct 2025)
    //   wells-fargo-center -> Xfinity Mobile Arena    (renamed Sep 2025)
    // They are pinned in the builder's PINNED map, not re-resolved.
    const venueIds = require('./data/venue-ids.json').ids;
```

Place the `require` at the top of the file with the other requires if the surrounding style prefers that; a top-level require is loaded once, which is what we want.

- [ ] **Step 8: Verify the backend locally**

The events handler makes **no database call** — `pg`'s pool connects lazily — so the API runs locally with only a Ticketmaster key. From the repo root:

```bash
node --check index.js
set -a; . ./.env; set +a
PORT=4055 ADMIN_SECRET=local-dev-only node index.js &
curl -s --retry 15 --retry-connrefused --retry-delay 1 "http://localhost:4055/api/public/events?venue=att-stadium&limit=3"
```

Expected: events at AT&T Stadium. Before Task 4 lands there is no `att-stadium` venue yet, so use `kia-center` and confirm it still returns Orlando Magic events — proving the map swap did not break the existing 25. Kill the server by PID when done.

- [ ] **Step 9: Commit**

```bash
git add web/src/lib/venue-resolve.mjs web/src/lib/venue-resolve.test.mjs web/scripts/build-venue-ids.mjs data/venue-ids.json web/package.json index.js
git commit -m "Resolve venue ids from data rather than a hardcoded map

The events endpoint validated venue slugs against 25 entries typed into
index.js. A venue added to the frontend fell outside it, the endpoint
400'd, and the page swallowed the failure and rendered zero events with
no error. The map is now generated and committed, so the two cannot
drift.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

### Task 3: Fit the API budget, and stop calling a football field a stage

Three small corrections, batched because each is one edit and none carries its own test cycle.

**Files:**
- Modify: `web/src/app/venues/[slug]/page.tsx`
- Modify: `web/src/components/VenuePriceDisplay.tsx`

- [ ] **Step 1: Lengthen the venue revalidate window**

In `web/src/app/venues/[slug]/page.tsx`, inside `getVenueEvents`, change the fetch option:

```ts
    const response = await fetch(`${apiUrl}/api/public/events?venue=${slug}&limit=10`, {
      // Six hours, matching the combo and team pages. Ticketmaster allows
      // 5,000 calls/day. At 25 venues an hourly window cost ~600; at ~190 it
      // would cost ~4,560 on its own and put the site over the limit.
      next: { revalidate: 21600 }
    });
```

- [ ] **Step 2: Label the stadium reference point correctly**

In `web/src/components/VenuePriceDisplay.tsx` line 60, the reference point is chosen as `venue.type === 'arena' ? 'Court' : 'Stage'`. A football stadium is neither. Replace with:

```tsx
            {venue.type === 'arena' ? 'Court' : venue.type === 'stadium' ? 'Field' : 'Stage'}
```

- [ ] **Step 3: Verify**

Run from `web/`: `npx tsc --noEmit` (clean), then `npm run check:design` (21 invariants).

- [ ] **Step 4: Commit**

```bash
git add web/src/app/venues/\[slug\]/page.tsx web/src/components/VenuePriceDisplay.tsx
git commit -m "Move venue pages to a six-hour window, and say Field on a stadium

Roughly 165 stadiums are being added. At the hourly window venue pages
alone would have cost ~4,560 Ticketmaster calls a day against a 5,000
limit.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

### Task 4: The NFL stadiums

Thirty stadiums, authored as the reference batch: it establishes the entry format every college batch copies, and it is the batch whose facts are easiest to verify, so format problems surface before they are replicated 134 times.

**Files:**
- Create: `web/src/data/stadiums/nfl.ts`
- Modify: `web/src/data/stadiums/index.ts`

**Interfaces:**
- Consumes: `Venue` from `../venue-types`.
- Produces: `export const nflStadiums: Record<string, Venue>`.

- [ ] **Step 1: Convert what already exists**

`web/src/data/worldcup.ts` holds vetted entries for eleven of these — MetLife, SoFi, Hard Rock, AT&T, Mercedes-Benz, Lumen Field, Levi's, Gillette, Lincoln Financial, NRG and Arrowhead — with real capacity, city, state, home teams and section detail. **Read it and convert those eleven first.** Its `sections` shape is `{ name, priceRange, description }` and must be mapped onto `{ name, tier }`; its `state` is a full state name and must become the two-letter code the `Venue` interface uses. Do not re-research what is already there; do check the capacity against a current source, since a World Cup configuration can differ from an NFL one.

- [ ] **Step 2: Research the remaining nineteen**

The thirty NFL stadiums are the home venues of all 32 teams (the Giants and Jets share MetLife; the Rams and Chargers share SoFi). For each, establish from a citable source: the current official name, city, two-letter state, seating capacity for football, and the home team or teams.

**Do not write any of these from memory.** Names change with sponsorship more often than any other field.

- [ ] **Step 3: Write the batch file**

Create `web/src/data/stadiums/nfl.ts`. Follow this shape exactly — it is the format every later batch copies:

```ts
import type { Venue } from '../venue-types';

export const nflStadiums: Record<string, Venue> = {
  'att-stadium': {
    id: 'att-stadium',
    name: 'AT&T Stadium',
    city: 'Arlington',
    state: 'TX',
    capacity: 80000,
    type: 'stadium',
    homeTeams: ['Dallas Cowboys'],
    description: 'AT&T Stadium seats 80,000 for Dallas Cowboys home games and expands past 100,000 for a Super Bowl or a College Football Playoff final, under a retractable roof and the two end-zone video boards that hang over the field. The 100 level sideline is the premium view; the 200 club levels sit behind glass with indoor access; the 400 upper deck is where the value is, and the corners of it are the cheapest seats in the building. TicketScan tracks when tickets for AT&T Stadium events go on sale, including presale windows that open before the public onsale.',
    keywords: ['AT&T Stadium tickets', 'Dallas Cowboys tickets', 'AT&T Stadium seating chart', 'AT&T Stadium events 2026', 'Arlington football tickets'],
    faqs: [
      { question: 'What are the best value seats at AT&T Stadium?', answer: 'The 400 level sideline sections give you the full field at the lowest sideline price in the building. The end-zone corners of the 400 level are cheaper still, and the video board is visible from everywhere.' },
    ],
    sections: [
      { name: 'Lower Sideline 110-118, 135-143', tier: 'lower' },
      { name: 'Lower End Zone 101-109, 119-127', tier: 'lower' },
      { name: 'Hall of Fame Club 216-222', tier: 'club' },
      { name: 'Main Concourse Club 240-250', tier: 'club' },
      { name: 'Upper Sideline 410-418, 435-443', tier: 'upper' },
      { name: 'Upper End Zone 401-409, 419-427', tier: 'upper' },
      { name: 'Suite Level', tier: 'suite' },
    ]
  },
  // ... 29 more, same shape ...
};
```

Rules for every entry:

- `id` equals the record key equals the slug. Slugs are lowercase, hyphenated, no ampersands: `att-stadium`, not `at&t-stadium`.
- `state` is the two-letter code.
- `capacity` is the football capacity as an integer, no separators.
- `type` is always `'stadium'`.
- `sections` has between 6 and 14 entries using only `lower`, `club`, `upper` and `suite`. **Name the real section ranges**, as above — "Lower Sideline 110-118, 135-143", never a bare "Lower Bowl". If a stadium's numbering cannot be verified, use verified zone names without ranges rather than inventing numbers.
- `description` is 60-110 words, and every fact in it is one you verified. No superlatives that apply to any stadium.
- `keywords` is 4-8 entries.
- `faqs` is 1-2 entries, answering something specific to this building.

- [ ] **Step 4: Compose the batch**

In `web/src/data/stadiums/index.ts`:

```ts
import type { Venue } from '../venue-types';
import { nflStadiums } from './nfl';

export const stadiums: Record<string, Venue> = { ...nflStadiums };
```

- [ ] **Step 5: Verify**

Run from `web/`: `npm test` — the Task 1 integrity tests now run over 55 venues and must pass.
Run: `npx tsc --noEmit` — clean.

Then confirm the count and spot-check three entries:

```bash
node --input-type=module -e "
const { stadiums } = await import('./src/data/stadiums/index.ts');
console.log('stadiums:', Object.keys(stadiums).length);
for (const s of ['att-stadium','arrowhead-stadium','lambeau-field']) {
  const v = stadiums[s];
  console.log(s, v ? \`\${v.name} | \${v.city}, \${v.state} | \${v.capacity} | \${v.sections.length} sections\` : 'MISSING');
}
" 2>/dev/null
```

Expected: 30 stadiums, all three present with plausible capacities.

- [ ] **Step 6: Commit**

```bash
git add web/src/data/stadiums/nfl.ts web/src/data/stadiums/index.ts
git commit -m "Add the 30 NFL stadiums

Eleven converted from the vetted World Cup venue data, nineteen
researched. Every capacity, section range and home team checked against
a source rather than recalled — these are 30 new indexed pages and a
wrong capacity is a wrong fact on all of them.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

### Task 5: The FBS stadiums

Roughly 134 stadiums, one per program in the trimmed college roster. Authored in batches of about fifteen so each batch is a reviewable unit; the batches are independent and share no file.

**Files:**
- Create: `web/src/data/stadiums/fbs-<n>.ts` (one per batch)
- Modify: `web/src/data/stadiums/index.ts` (one import and one spread per batch)

**Interfaces:**
- Consumes: `Venue` from `../venue-types`.
- Produces: `export const fbsStadiums<N>: Record<string, Venue>`.

- [ ] **Step 1: Take the program list from the roster**

The authoritative list of programs is the `college-football` entries in `web/src/data/teams.ts` after the FBS trim, and the full list is written out in
`.superpowers/sdd/2026-09-03-team-pages/task-2b-report.md`. Work from that, not from a recalled conference list. Each program needs exactly one home stadium.

- [ ] **Step 2: Author each batch**

Follow **Task 4 Step 3's format exactly** — same fields, same rules, same section-naming discipline. Each batch file exports its own record:

```ts
import type { Venue } from '../venue-types';

export const fbsStadiums1: Record<string, Venue> = {
  'kyle-field': {
    id: 'kyle-field',
    name: 'Kyle Field',
    city: 'College Station',
    state: 'TX',
    capacity: 102733,
    type: 'stadium',
    homeTeams: ['Texas A&M Aggies'],
    description: '...',
    keywords: ['Kyle Field tickets', 'Texas A&M football tickets', 'Kyle Field seating chart'],
    faqs: [{ question: '...', answer: '...' }],
    sections: [
      { name: 'Lower Sideline 101-131', tier: 'lower' },
      // ...
    ]
  },
  // ... about fourteen more ...
};
```

`homeTeams` must use the **program name as it appears in `teams.ts`**, so the team page's venue link resolves. Where two programs share a stadium, list both.

**Slugs must be unique across every batch, and stadium names repeat far more than they look
like they do.** Nebraska, Illinois, Clemson, Indiana and Kansas all play at a "Memorial Stadium";
California's is "California Memorial Stadium". Two batches each emitting `memorial-stadium` do
not collide loudly — the spread keeps one and silently deletes the other school's venue. So:
prefer the stadium's full official name where it disambiguates (`california-memorial-stadium`),
and where it genuinely does not, qualify the slug with the school
(`memorial-stadium-nebraska`). The `no two batches define the same slug` test is what catches a
miss, and it only works because batches are compared pairwise rather than after composition.

**Omit rather than approximate.** A program whose stadium name, city or capacity cannot be verified is left out of the batch and reported. It keeps its team page and loses only the venue panel, which the design already tolerates.

- [ ] **Step 3: Compose each batch**

In `web/src/data/stadiums/index.ts`, add one import and one spread per batch, keeping both alphabetical:

```ts
import type { Venue } from '../venue-types';
import { nflStadiums } from './nfl';
import { fbsStadiums1 } from './fbs-1';
import { fbsStadiums2 } from './fbs-2';

export const stadiums: Record<string, Venue> = {
  ...nflStadiums,
  ...fbsStadiums1,
  ...fbsStadiums2,
};
```

- [ ] **Step 4: Verify after each batch**

Run from `web/`: `npm test` and `npx tsc --noEmit`. The integrity tests run over every venue composed so far and must pass before the next batch starts.

- [ ] **Step 5: Commit each batch separately**

```bash
git add web/src/data/stadiums/fbs-<n>.ts web/src/data/stadiums/index.ts
git commit -m "Add FBS stadiums, batch <n>

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

- [ ] **Step 6: Check coverage once every batch has landed**

```bash
node --input-type=module -e "
const { stadiums } = await import('./src/data/stadiums/index.ts');
const { getTeamsByLeague } = await import('./src/data/teams.ts');
const homes = new Set();
for (const v of Object.values(stadiums)) for (const t of v.homeTeams || []) homes.add(t);
const missing = getTeamsByLeague('college-football').filter((t) => !homes.has(t.name));
console.log('stadiums:', Object.keys(stadiums).length);
console.log('FBS programs without a stadium:', missing.length);
for (const t of missing) console.log('  ', t.name);
" 2>/dev/null
```

Report the count and the list. These are the programs whose team pages render with no venue panel.

---

### Task 6: Resolve the new venue ids, and wire the home venue links

**Files:**
- Modify: `data/venue-ids.json` (regenerated)
- Modify: `web/src/data/teams.ts` (add `homeVenueSlug`)
- Create: `web/scripts/smoke-venues.mjs`
- Modify: `web/package.json` (add `smoke:venues`)

- [ ] **Step 1: Regenerate the id map over the full venue set**

Run from `web/`:

```bash
TICKETMASTER_API_KEY=$(grep -hoE "TICKETMASTER[A-Z_]*=.*" ../.env | head -1 | cut -d= -f2 | tr -d '"'"'"' ') npm run build:venue-ids
```

Report the resolved and unresolved counts and every unresolved slug. **A venue that does not resolve must be removed from its batch file**, because the page would render and list nothing.

- [ ] **Step 2: Assert the map and the venues cannot drift apart**

Append to `web/src/lib/venues.test.mjs`. This is the test that would have caught the original
defect — a venue present in the data but absent from the backend's map renders a complete page
listing nothing, with no error anywhere:

```js
test('every venue has a backend id, and every backend id has a venue', async () => {
  const { readFileSync } = await import('node:fs');
  const { ids } = JSON.parse(
    readFileSync(new URL('../../../data/venue-ids.json', import.meta.url), 'utf8'),
  );
  for (const slug of Object.keys(venues)) {
    assert.ok(ids[slug], `venue "${slug}" has no Ticketmaster id — its page would list no events`);
  }
  for (const slug of Object.keys(ids)) {
    assert.ok(venues[slug], `id map has "${slug}" with no matching venue`);
  }
});
```

Run from `web/`: `npm test`. It must pass before the smoke check is worth running.

- [ ] **Step 3: Write the smoke check**

Create `web/scripts/smoke-venues.mjs`:

```js
// Samples resolved venues and asserts the events actually happen there. A wrong
// venue id renders a working page listing another building's events — nothing
// else in the pipeline catches that.
import { readFileSync } from 'node:fs';

const KEY = process.env.TICKETMASTER_API_KEY;
if (!KEY) { console.error('TICKETMASTER_API_KEY is required.'); process.exit(1); }

const { ids } = JSON.parse(readFileSync(new URL('../../data/venue-ids.json', import.meta.url), 'utf8'));
const { venues } = await import('../src/data/venues.ts');

const SAMPLE = Number(process.env.SAMPLE || 30);
const slugs = Object.keys(ids).sort(() => Math.random() - 0.5).slice(0, SAMPLE);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let bad = 0;
for (const slug of slugs) {
  const want = venues[slug];
  if (!want) { console.log(`  ORPHAN      ${slug} — in the id map but not in venues`); bad += 1; continue; }
  const res = await fetch(`https://app.ticketmaster.com/discovery/v2/events.json?apikey=${KEY}&venueId=${ids[slug]}&size=3`);
  const json = await res.json();
  const events = (json._embedded && json._embedded.events) || [];
  if (!events.length) { console.log(`  no events   ${slug} — offseason or stale id`); continue; }
  const wrongCity = events.filter((e) => {
    const v = ((e._embedded && e._embedded.venues) || [])[0] || {};
    return !v.city || v.city.name.toLowerCase() !== want.city.toLowerCase();
  });
  if (wrongCity.length) {
    bad += 1;
    console.log(`  WRONG CITY  ${slug} (${ids[slug]}) -> ${wrongCity[0].name} in ${((wrongCity[0]._embedded||{}).venues||[{}])[0].city?.name}`);
  }
  await sleep(250);
}

console.log(`\nVENUE SMOKE: ${slugs.length - bad}/${slugs.length} resolved to the right building`);
if (bad) console.log('Any WRONG CITY or ORPHAN line is a real defect.');
```

Add to `web/package.json` `"scripts"`, after `"smoke:teams"`:

```json
    "smoke:venues": "node scripts/smoke-venues.mjs",
```

Run it. **Any `WRONG CITY` or `ORPHAN` line is a defect** — report it and stop.

- [ ] **Step 4: Wire homeVenueSlug onto the teams**

This is the step deferred out of the team-pages plan, now that the venues exist. For every team in `web/src/data/teams.ts` whose name appears in some venue's `homeTeams`, set `homeVenueSlug` to that venue's key.

Do it by matching data, not from memory:

```bash
node --input-type=module -e "
const { venues } = await import('./src/data/venues.ts');
const { getAllTeams } = await import('./src/data/teams.ts');
const byTeam = {};
for (const [slug, v] of Object.entries(venues)) for (const t of v.homeTeams || []) byTeam[t] = slug;
for (const t of getAllTeams()) if (byTeam[t.name]) console.log(t.slug, '->', byTeam[t.name]);
" 2>/dev/null
```

Some venue `homeTeams` use a different name form than `teams.ts` — `LA Kings` against `Los Angeles Kings`, for instance. Reconcile those by **editing the venue's `homeTeams` to the team's name in `teams.ts`**, so one spelling is authoritative, then re-run.

`homeVenueSlug` goes **after** `league` in each entry, preserving the single-line field order `slug`, `name`, `league`, `homeVenueSlug` — a builder script parses this file with a regex anchored on that order.

- [ ] **Step 5: Verify**

Run from `web/`: `npm test`, `npx tsc --noEmit`, `npm run check:design`.

```bash
node --input-type=module -e "
const { getAllTeams } = await import('./src/data/teams.ts');
const all = getAllTeams();
console.log('teams with a venue guide:', all.filter(t=>t.homeVenueSlug).length, 'of', all.length);
" 2>/dev/null
```

- [ ] **Step 6: Commit**

```bash
git add data/venue-ids.json web/src/data/teams.ts web/src/data/stadiums web/scripts/smoke-venues.mjs web/package.json
git commit -m "Resolve the stadium venue ids and link teams to their home venue

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

### Task 7: Daily refresh, build verification, and follow-ups

**Files:**
- Modify: `marketing-agents/scripts/run-daily.sh`
- Create: `docs/superpowers/plans/2026-09-04-stadium-venues-followups.md`

- [ ] **Step 1: Wire the daily refresh**

In `marketing-agents/scripts/run-daily.sh`, find the `npm run build:teams` block by content and add an equivalent block immediately after it, matching its structure exactly including the `PIPESTATUS[0]` check and the non-fatal `WARNING:`:

```bash
    # Venue ids drift when a building is renamed or Ticketmaster re-keys it.
    # Non-fatal: a stale map still points at mostly the right events.
    ( cd "$PROJECT_DIR/web" && npm run build:venue-ids ) 2>&1 | tee -a "$LOG_FILE"
    if [ "${PIPESTATUS[0]}" -ne 0 ]; then echo "WARNING: venue id refresh failed; previous map left intact" | tee -a "$LOG_FILE"; fi
```

Add `data/venue-ids.json` to the `COMMIT_PATHS` array.

Run `bash -n marketing-agents/scripts/run-daily.sh` from the repo root and confirm it is clean. Do not execute the script.

- [ ] **Step 2: Full verification**

```bash
cd web && npm test && npm run check:design && npx tsc --noEmit && npm run build
```

Expected: tests pass, 21 invariants, clean types, and a build whose page count rose by roughly the stadium count. Confirm in the route table that `/venues/[slug]` still prerenders and that the build did not error on a Ticketmaster rate limit; if it did, note it rather than shortening any revalidate window.

- [ ] **Step 3: Write the follow-ups note**

Create `docs/superpowers/plans/2026-09-04-stadium-venues-followups.md` recording:

- the stadium count by league, and every FBS program left without one, with the reason;
- every venue that failed id resolution and was therefore omitted;
- that `findVenue` in `venues.ts` matches by two-way substring, which was safe across 25 arenas and is much less safe across ~190 venues — a short stadium name can match a longer unrelated one, and this deserves a tightening pass;
- the recomputed Ticketmaster daily budget, and that venue pages are deliberately on a six-hour window;
- that capacities are point-in-time and go stale with renovations;
- that the id map is regenerated nightly while the stadium guides themselves are hand-owned source.

- [ ] **Step 4: Commit**

```bash
cd .. && git add marketing-agents/scripts/run-daily.sh docs/superpowers/plans/2026-09-04-stadium-venues-followups.md
git commit -m "Refresh venue ids daily, and record the stadium follow-ups

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>"
```

---

## Verification checklist

- [ ] `npm test` passes, including the venue integrity tests over every composed venue.
- [ ] `npm run check:design` passes at 21 invariants.
- [ ] `npx tsc --noEmit` is clean.
- [ ] `npm run build` completes and the page count rose by roughly the stadium count.
- [ ] `npm run smoke:venues` reports no `WRONG CITY` and no `ORPHAN` lines.
- [ ] The 25 pre-existing venue ids are reproduced exactly, with `footprint-center` and `wells-fargo-center` still pinned to their renamed buildings.
- [ ] `/venues/att-stadium` lists Cowboys events; `/venues/kyle-field` lists Texas A&M events.
- [ ] `/teams/dallas-cowboys` shows the AT&T Stadium panel with a capacity and a working seating-guide link.
- [ ] Every stadium in `venues` has an entry in `data/venue-ids.json`, and every entry in that map has a venue.
