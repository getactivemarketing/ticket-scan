# TicketScan Growth & Retention — Week of 2026-12-26

## Executive decision

Make measurement and first-save activation the only growth priorities for the next two weeks. Keep discovery, saved events, venue guides, onsale/presale details, and ordinary outbound seller links free. Use affiliate revenue as the near-term monetization path. Do not launch referral rewards, a paywall, or automated win-back until attribution, consent, delivery, and return telemetry are working.

TicketScan's price-tracking systems remain unavailable. No public or lifecycle copy should promise price monitoring, history, alerts, trends, predictions, or buy-timing advice.

## Evidence snapshot

Source: live deployed admin API checked 2027-01-01, `docs/HANDOFF.md`, `marketing-agents/PRODUCT-STATUS.md`, and the 2027-01-01 analytics/tracking reports.

| Metric | This week/current | Last available | Interpretation |
|---|---:|---:|---|
| Registered users | 285 | 284 on 2026-12-25 | +1 user; low volume |
| New users in rolling 7 days | 1 | 1 | Directional only |
| Saved-event rows | 265 | 265 | No measured growth this week |
| Active newsletter subscribers | 8 | 8 | Flat, very small list |
| Favorites | 36 | Not comparable | Current total only |
| Drip sends recorded | 0 | 0 | Delivery/telemetry failure, not demand evidence |
| Pending drip users | 20 returned | 20 returned | Do not send the backlog automatically |
| Churned users (14d inactive) | N/A | N/A | No reliable last-seen field |
| Win-back success | N/A | N/A | No delivery/open/click/return events |

The latest complete cohort snapshot found 123 users with no saved item and 17 users with three or more saved rows. Treat these as activation hypotheses, not current funnel rates.

## Churn deep-dive

### Churn metrics

| Metric | This week | Last week | Trend |
|---|---:|---:|---|
| Users churned (14d+ inactive) | N/A | N/A | Not measurable |
| Churn rate | N/A | N/A | Not measurable |
| Average active days before churn | N/A | N/A | Not measured |
| Win-back success rate | N/A | N/A | No campaign telemetry |

Do not label users as churned from signup age or saved-row counts. The API exposes neither durable activity nor a complete session/event ledger.

### Testable patterns

1. The largest loss is likely before the first saved event; this is the strongest measurable activation proxy.
2. A saved event needs a concrete return reason: date, venue facts, onsale/presale details, or a seller link.
3. The drip campaign cannot currently be treated as a retention lever because zero sends are recorded and 20 users remain pending.
4. Users with multiple saved events are the best initial referral-beta audience, but referral lift must be tested rather than assumed.

### Prevention actions

1. Ship the guided first-save flow for new users with zero saved rows. Measure first save within 24 hours.
2. Add a saved-event return card showing date, venue guide, onsale/presale timing when available, and one next action.
3. Repair `signup_completed`, `watchlist_added`, second-session, and outbound-seller-click telemetry before optimizing lifecycle copy.
4. Quarantine the 20 pending drip users until consent, suppression, delivery, and unsubscribe behavior are verified.

## Referral program decision

Prepare an invite-only beta for users with at least two saved events, but do not expose rewards yet. The first reward should be status or early access to a real discovery/venue feature—not cash, discounts, or unavailable pricing functionality.

### Proposed mechanic

- Share link: `https://www.ticketscan.io/?ref=[CODE]`.
- Persist first-touch referral and UTM values through signup for 30 days.
- Qualify only after server-confirmed signup plus first saved event.
- Reject self-referrals, duplicate accounts, rapid bursts, and reversed/deleted accounts.
- Milestones: 1 qualified referral = Scout badge; 3 = early feature access; 10 = founding-community recognition.

### Launch gate and metrics

Server-side attribution must be idempotent and reconciled against signups and saved rows. Add a kill switch and manual review queue. Measure share rate, referred signup rate, first-save qualification rate, fraud rate, 14-day return, and seller-click rate. Do not calculate a viral coefficient until sample size is adequate.

## Pricing and monetization recommendation

### Decision: affiliate-first now; subscriptions later; advertising last

1. Repair seller-link attribution and disclosure, then reconcile CJ clicks with qualified clicks and commissions.
2. Continue the TicketNetwork/CJ feed path; the October affiliate report recorded roughly 1,000 clicks and no sales, so improve event-level destination quality before buying traffic.
3. Keep discovery, venue information, saved-event organization, onsale/presale details, and standard seller links free.
4. Defer billing until a live paid benefit exists and first-save/return behavior is measurable.
5. Defer display ads until audience scale and affiliate conversion justify the attention cost.

### Future paid hypothesis

After measurement is reliable, test $5–$7/month or about $49/year for a live convenience feature such as saved-event organization, exports, or priority support. Do not sell unavailable pricing functionality.

### Stress test

| Check | Status | Reason |
|---|---|---|
| Revenue path | ⚠️ | Affiliate path exists, but seller conversion is not instrumented |
| Customer integrity | ✅ | Free discovery and neutral seller handoff align with user value |
| Pricing validation | ⚠️ | Paid feature and willingness-to-pay are untested |
| Demand evidence | ⚠️ | 265 saved rows show intent, not payment demand |
| Traffic-to-money | ⚠️ | Seller-click and purchase attribution are missing |
| Scalability | ✅ | SEO/event/venue content can scale if verified |
| Automation readiness | ⚠️ | Drip and analytics telemetry are incomplete |
| LTV > 3× CAC | N/A | No revenue, retention, or CAC data |
| Payback < 3 months | N/A | No paid model yet |
| Gross margin ≥70% | ⚠️ | Likely for software, unverified with affiliate/API costs |

Current constraint: measurement. The one action is to ship and validate the event contract for signup → event view → saved event → seller click, with consent-aware UTM persistence.

## Feature launch: Saved-Event Starter Loop

Launch this as an activation improvement, not a monetization event.

### Pre-launch — two weeks

- Add a post-signup path: “Find one event to save.”
- Preserve search context through registration.
- After a confirmed save, show the date, venue, onsale/presale details when available, venue guide, and seller link.
- Instrument success-only events and validate them in GTM/GA4 DebugView.
- Prepare one consented email, one blog explainer, and three social assets.

### Launch day

- Release the guided first-save flow.
- Publish the explainer: “How to keep your event shortlist organized.”
- Post to X, Instagram, and Facebook only after UTMs persist correctly.
- Keep the CTA factual: “Find an event to save.”

### Post-launch — days 2–14

- Review first-save conversion, time-to-save, saved-event revisit, venue-guide opens, onsale opens, and seller clicks.
- Interview users who searched but saved nothing.
- Iterate the first-save prompt before adding rewards or upgrade pressure.

### Success metrics

- Primary: first saved event within 24 hours; directional target 50% after a useful cohort exists.
- Secondary: 25% of new saved-event users revisit within 14 days; seller-click rate measured by source.
- Guardrails: no increase in signup errors, duplicate saves, unsubscribes, or unsupported claims.

## Paywall and upgrade flow

Do not ship a paywall this week. A paywall before activation measurement would add friction without a proven paid benefit.

Future touchpoints, only after billing and entitlements are live:

1. **Saved-event organization limit:** contextual inline card; never block discovery, venue guides, timing details, or seller links.
2. **Live export or grouping feature:** show a preview modal with an exact benefit and dismiss option.
3. **Post-value prompt:** after two saved events and one return, show a one-time inline banner, not an interruptive modal.

Required before launch: billing, entitlements, cancellation, refunds, support, impression/click/checkout/purchase/cancel/error events, and accurate monthly/annual pricing.

## Cross-agent handoffs

- **Email:** use `win-back-sequence-2027-01-01.md`; draft only until lifecycle telemetry and delivery are verified.
- **CRO:** use `onboarding-improvements-2027-01-01.md`; own the first-save experiment and success-only event validation.
- **Content:** use `launch-content-requests-2027-01-01.md`; publish only verified event, venue, timing, and general checkout guidance.
- **Social:** use `launch-social-plan-2027-01-01.md`; no unavailable product claims and no untracked referral push.

## Decision gates

1. No automated win-back until consent, suppression, delivery, unsubscribe, bounce, and return checks pass.
2. No referral rewards until attribution is server-side, idempotent, and self-referral-resistant.
3. No premium billing until a live paid benefit and measurable activation loop exist.
4. No public copy may imply price monitoring, price history, alerts, predictions, or buy/wait/hold guidance.
