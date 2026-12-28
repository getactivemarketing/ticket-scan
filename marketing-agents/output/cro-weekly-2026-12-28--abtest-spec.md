# A/B Test Specification — Search-first Homepage Hero

**Page:** `/`

**Status:** Ready for implementation after funnel instrumentation. Do not call
a winner from the current data because the required events do not exist.

**Hypothesis:** If the homepage primary CTA sends visitors to event search and
positions account creation as the way to save an event for later, first-search
initiation will increase by 15% relative to the current hero because visitors
can experience value before committing to an account. The 15% is a proposed
minimum detectable effect, not an observed forecast.

**Control:** `Get Started Free` → `/register`. Secondary: `See How It Works`.

**Variant:** `Find Events` → `/dashboard`. Secondary: `Save events for later`
→ `/register`. Supporting copy: “Search events, check onsale details, and save
the ones you want to revisit.”

**Primary metric:** `search_submit / eligible homepage sessions`.

**Secondary metrics:** homepage CTA click-through, search success rate,
zero-result recovery click, registration completion, first saved event within
24 hours, seller outbound click-through, and 7-day return visit.

**Guardrails:** seller outbound clicks per session, API errors, duplicate
registration errors, accessibility, and claim accuracy. Neither arm may
mention price tracking, price history, price alerts, trends, or buy/wait calls.

**Sample size:** Establish a seven-day baseline first. Then calculate sample
size for a two-proportion test using the baseline, 80% power, and a predeclared
alpha. If traffic is too low, use at least 100 eligible sessions per arm and
14 days as an instrumentation sanity check, but do not declare a winner from
that small sample.

**Duration:** Minimum 14 days after clean event collection, covering a full
weekday/weekend cycle. Extend for low traffic or changed traffic mix.

**Implementation:**

1. Assign variants deterministically in a first-party cookie.
2. Push `hero_variant_view` and `homepage_cta_click` events.
3. Add `search_submit`, `search_success`, `register_success`,
   `watchlist_add_success`, and `seller_outbound_click`.
4. Preserve the same layout, accessibility labels, and visual hierarchy.
5. Analyze new versus returning visitors and landing-page source separately.

**Decision rule:** Ship the variant only if it improves the primary metric at
the predeclared threshold without reducing saved events or seller clicks.
