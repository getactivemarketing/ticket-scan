# Paid Ads Weekly Report — Week of December 21, 2026

**Owner:** Paid Ads Manager  
**Product:** TicketScan  
**Platforms in scope:** Google Search, Google Display, Meta  
**Reporting window:** December 14–20, 2026  
**Status:** Strategy and creative prepared; no platform campaign was launched from this workspace.

## Summary

No authenticated Google Ads or Meta Ads export, ad-account connector, or spend ledger is present in the workspace. The current analytics audit also confirms that GTM loads but conversion events and UTM attribution are missing or unverified. The figures below are therefore **N/A, not zero**.

| Metric | This Week | Last Week | Change |
|---|---:|---:|---:|
| Total spend | N/A | N/A | N/A |
| Impressions | N/A | N/A | N/A |
| Clicks | N/A | N/A | N/A |
| CTR | N/A | N/A | N/A |
| Conversions | N/A | N/A | N/A |
| CPA | N/A | N/A | N/A |
| ROAS | N/A | N/A | N/A |

### Why the report cannot rank performance yet

- No platform-level delivery or cost export is available.
- `signup_complete`, `watchlist_add`, `newsletter_subscribe`, `onsale_cta_click`, and `outbound_seller_click` are not durably instrumented.
- UTM capture and persistence were not found.
- The admin surface does not expose landing-page sessions, traffic sources, or attributed conversions.
- The `/onsale` route has had a live 404 check and must be verified before it is used as a campaign destination.

The December 18 tracking audit and December 20 validation both support these findings. Do not infer CPA, ROAS, or a winning organic post from the available files.

## By campaign

| Campaign | Platform | Spend | Clicks | Conversions | CPA | Decision |
|---|---|---:|---:|---:|---:|---|
| No verified active campaign export | Google / Meta | N/A | N/A | N/A | N/A | Do not scale or pause based on unavailable data |

## By platform

| Platform | Current evidence | Recommendation |
|---|---|---|
| Google Search | No account data available | Best first test because intent is explicit and budget can be tightly capped |
| Google Display | No audience lists, frequency, or conversion data available | Hold until first-party conversion events and remarketing audiences exist |
| Meta | No pixel/event export or audience-size evidence available | Hold broad prospecting; use only after event instrumentation and a compliant retargeting audience exist |

## Key insights

1. **Measurement is the binding constraint.** GTM presence is not conversion tracking. A campaign cannot be judged on CPA or ROAS until the site records successful actions and preserves campaign attribution.
2. **The safest current value proposition is event discovery and planning.** TicketScan can help people find events, check onsale/presale information, browse venue guides, save events, and follow links to seller or organizer pages.
3. **The first paid test should be narrow and high intent.** Target people actively searching for presale preparation or ticket-buying checklists, rather than broad “cheap tickets” demand that would invite unsupported price expectations.
4. **Do not buy traffic to the broken or unverified path.** Verify `/onsale` and choose either the 2027 planner landing page or `/dashboard` only after the destination, form, and event contract are confirmed.
5. **The homepage likely needs a search-first path.** The CRO audit recommends sending the primary homepage CTA to `/dashboard` and making account creation the persistence step. That is a product/CRO change, not something paid media should conceal with more spend.

## Budget recommendation

**Recommended action: hold broad spend; approve one capped Search pilot only after tracking QA.**

Proposed pilot:

- Google Search: **$15/day**, 7 days, maximum **$105**.
- One tightly themed ad group: presale/onsale planning and ticket-buying checklist terms.
- Location: United States and Canada initially; exclude locations where the landing page or event coverage is not useful.
- Bidding: start with a conservative traffic objective; switch to conversion bidding only after verified conversion volume exists.
- Do not add Display or Meta budget this week.

The pilot is a learning budget, not a forecast. Pause if search-term quality is poor, the destination breaks, or spend produces no measurable primary events after tracking is fixed. Do not raise the cap without a verified CPA baseline.

## New campaign / test brief

### Campaign: Presale Planner — high-intent Search pilot

**Launch status:** Ready for platform setup; not launched because no account access or conversion instrumentation is available in this workspace.

**Hypothesis:** People searching for how to prepare for an upcoming presale or onsale will respond to a practical planner that reduces avoidable mistakes—wrong date, wrong venue, unclear delivery, or an overlooked final checkout term. A focused planner CTA should produce more qualified engagement than a generic “find cheap tickets” message while staying within TicketScan’s current product capabilities.

**Audience:** US and Canadian fans searching for concert, sports, theater, tournament, presale, onsale, ticket queue, ticket delivery, or venue-seat-planning help.

**Suggested keyword themes:**

- `concert presale tips`
- `how to prepare for ticket presale`
- `ticket onsale checklist`
- `what to check before buying concert tickets`
- `ticket delivery and transfer checklist`

Use phrase and exact match first. Add negatives such as `jobs`, `careers`, `login`, `customer service`, `refund`, `scam report`, `free tickets`, `coupon`, `pdf template free`, and unrelated sports scores. Review search terms daily during the pilot.

**Landing page:** The 2027 Presale & Onsale Planner, if the lead-form/download flow is live and tested. Fallback: `/dashboard` with copy that matches the ad: “Find the event, check onsale details, and save it for later.” Do not use `/onsale` until its live status is verified.

**Primary conversion:** `newsletter_subscribe` or confirmed planner download after form submission.  
**Secondary conversions:** `search_submit`, `event_viewed`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click`.  
**Success criteria:** First establish event volume. Then judge on qualified conversion rate and cost per confirmed subscriber/download after at least 7 days or 100 clicks, whichever comes later. No winner/loser decision is valid without attributable events.

**Creative variable:** Hold audience, landing page, and offer constant; test headline/description language only.

## Fresh ad variations

### Google Search — 5 responsive-search copy sets

**Set 1 — planning utility**

- Headlines: `Plan Your Next Ticket Buy` · `Presale Checklist for Fans` · `Check Dates, Venue & Terms` · `Find Events on TicketScan`
- Descriptions: `Get a practical checklist for presales and onsales. Check the event, venue, delivery details and final terms before you buy.`

**Set 2 — date and time clarity**

- Headlines: `Never Miss the Onsale Time` · `Check Presale Dates Clearly` · `Use Local Event Details` · `Save Events to Revisit`
- Descriptions: `Find event and onsale information in one place. Save the events you want to revisit, then verify current details at checkout.`

**Set 3 — venue-first**

- Headlines: `Know the Venue Before You Buy` · `Browse Seating & Venue Guides` · `Find Concerts, Sports & More` · `TicketScan Event Search`
- Descriptions: `Explore venue sections, capacity and practical tips alongside event information. Follow the seller or organizer link for current terms.`

**Set 4 — consumer checklist**

- Headlines: `A Better Ticket-Buying Checklist` · `Check Delivery Before Paying` · `Confirm Date, Seats & Seller` · `Plan Before the Queue Opens`
- Descriptions: `Check ticket type, delivery method, event date and final checkout terms before payment. Start with a free event search.`

**Set 5 — broad discovery**

- Headlines: `Find Your Next Live Event` · `Search Concerts & Sports` · `Save Events for Later` · `Start Free on TicketScan`
- Descriptions: `Search upcoming concerts, sports, theater and more. Review onsale information, browse venue guides and keep events in one place.`

### Meta — 4 primary-text and headline combinations

**Meta 1 — checklist**

- Primary text: `The queue is not the time to discover the event rules. Write down the date, venue, ticket type, delivery method and three acceptable sections first.`
- Headline: `Use the presale checklist`
- CTA: `Learn More`

**Meta 2 — venue context**

- Primary text: `A venue map can change with the event. Check the event details, read the venue guide, and confirm the current terms on the linked seller or organizer page.`
- Headline: `Plan the event before you buy`
- CTA: `Learn More`

**Meta 3 — onsale timing**

- Primary text: `Save the local onsale time, confirm your access method, and keep a backup section ready. TicketScan helps you find the event and revisit the details.`
- Headline: `Be ready before onsale`
- CTA: `Sign Up`

**Meta 4 — consumer trust**

- Primary text: `Before you pay: check the exact date, ticket type, delivery timing, final checkout total and the seller’s terms. A five-minute check can prevent a frustrating surprise.`
- Headline: `Check the details before payment`
- CTA: `Learn More`

### Display / social image concepts — 3

**Concept 1: “Before the queue opens”**

- Visual: calendar card with event name, local time, venue, and three blank backup sections.
- Overlay: `Be ready before onsale.`
- Supporting copy: `Check the event. Plan your options. Verify the terms.`

**Concept 2: “Six checks before payment”**

- Visual: clean six-item checklist: event, date, venue, ticket type, delivery, final total.
- Overlay: `Check these before you pay.`
- Supporting copy: `Use TicketScan to find events and venue information, then confirm current details at checkout.`

**Concept 3: “Same event, clearer plan”**

- Visual: split panel—event card on the left, venue section guide on the right, no prices or savings language.
- Overlay: `Find the event. Know the venue.`
- Supporting copy: `Search upcoming events, check onsale information and save the ones you want to revisit.`

## Testing framework

- Test one variable at a time: headline first, then description, then image/format.
- Keep each variant live for at least 3 days or 100 clicks before a directional read, unless policy, relevance, or broken-destination issues require an earlier pause.
- Use `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content` only after persistence is implemented.
- Primary event names should be stable and typed: `newsletter_subscribe`, `signup_complete`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click`.
- Do not send email addresses, JWTs, target prices, raw API responses, or price fields into GTM.
- Record the ad ID, landing URL, search terms, spend, clicks, and confirmed event counts in the next report.

## Competitive ad intelligence

### What was checked

Google’s [Ads Transparency Center](https://adstransparency.google.com/?platform=SEARCH&region=US) is the right source for advertiser-level verification, but public search results did not expose a reliable, brand-specific ad inventory for SeatGeek, StubHub, or Vivid Seats in this run. No competitor ad copy is presented here as verified fact. The [Google Ads Transparency FAQ](https://adstransparency.google.com/faq?hl=en&question=1&region=US) explains the tool’s scope.

### Qualitative positioning to watch

- **SeatGeek:** discovery, seat-view utility, and product-led search are the likely comparison set. TicketScan should own plain-language event planning and venue context rather than imitate unsupported predictive-price claims.
- **StubHub:** marketplace breadth, resale availability, delivery and buyer-protection language are the likely comparison set. TicketScan can be the neutral pre-checkout research layer and should be clear that it is not the seller.
- **Vivid Seats:** broad event inventory, marketplace convenience, and promotions are the likely comparison set. TicketScan should avoid discount or savings claims it cannot substantiate and focus on verified event facts, onsale timing, and venue guidance.

### Gap to exploit

Build a calm “before you buy” message: exact event, date, venue, ticket type, delivery timing, seller/organizer, and final checkout terms. This is useful across primary and resale destinations and does not require TicketScan price data.

### Brand-term check

No verified brand-term impression or auction report is available. Add a protected TicketScan campaign only after confirming whether competitors are bidding on the brand in the Google Ads account.

## Landing-page performance handoff to CRO Agent

There is no page-level performance data to hand off this week. The CRO audit identifies these testable changes:

1. Make the homepage primary CTA `Find Events` → `/dashboard`; keep signup as the save-event path.
2. Preserve the original event/search context through registration.
3. Verify the planner download or route `/dashboard` before sending paid traffic.
4. Instrument landing-page view, search submit, signup success, newsletter subscribe, watchlist add, onsale click, and seller outbound click.

## Organic-content handoff

No measured organic winner is approved for paid boosting. The social team’s 2027 presale/onsale checklist and planner are the best editorial candidates for a controlled paid test because they are timely, practical, and compatible with current product status. Treat that as a creative hypothesis, not performance proof.

## Conversion-data handoff to Analytics Agent

Before the next paid-media review, provide:

- platform spend, impressions, clicks, CTR, CPC, conversions, CPA, and search-term data;
- landing-page sessions by UTM campaign and content;
- confirmed `signup_complete`, `newsletter_subscribe`, `watchlist_add`, `onsale_cta_click`, and `outbound_seller_click` counts;
- destination HTTP checks and form/download completion checks;
- a stable 7-day attribution window.

## Guardrails

Do not use or imply TicketScan price tracking, price history, price trends, price-drop alerts, target-price alerts, buy/wait/hold calls, “lowest price,” savings statistics, or any statistic drawn from TicketScan price data. Do not describe watchlist items as events being monitored for price. TicketScan is not the ticket seller; current inventory, fees, delivery, and checkout terms must be verified on the linked seller or organizer page.

## Sources

- [TicketScan homepage](https://www.ticketscan.io/)
- [TicketScan ticket-buying FAQ](https://www.ticketscan.io/faq)
- [Google Ads Transparency Center](https://adstransparency.google.com/?platform=SEARCH&region=US)
- [Google Ads Transparency FAQ](https://adstransparency.google.com/faq?hl=en&question=1&region=US)
- Internal: `marketing-agents/output/tracking-audit-2026-12-18.md`
- Internal: `marketing-agents/output/tracking-validation-2026-12-20.md`
- Internal: `marketing-agents/output/cro-weekly-2026-12-21.md`
- Internal: `marketing-agents/PRODUCT-STATUS.md`
