# Popup and Modal Strategy — 2026-12-07

## Current-state finding

The repository clearly contains reusable newsletter forms, including homepage and footer placements. A separate timed or exit-intent popup was not identifiable in the inspected frontend source. Treat popup existence, trigger timing, and current conversion rate as unverified until Analytics or a live browser audit confirms them.

## Recommended surfaces

### 1. Newsletter inline card — default capture

- **Trigger:** Render on homepage, onsale calendar, blog posts, and relevant venue pages; no interruption.
- **Headline:** “Get upcoming onsale dates in your inbox”
- **Body:** “Receive selected onsale and presale dates, venue guides, and practical ticket-buying tips. Unsubscribe anytime.”
- **CTA:** “Subscribe”
- **Frequency:** Persistent placement; one successful subscription removes the form for that user/browser.
- **Mobile:** Full-width stacked input and button; no modal.
- **Expected rate:** Establish baseline; do not invent a target before event instrumentation exists.

### 2. Save-intent modal — account creation

- **Trigger:** Anonymous user selects the watchlist/save action on an EventCard.
- **Headline:** “Save this event for later”
- **Body:** “Create a free account to revisit the event date, venue, onsale details, and seller links.”
- **CTA:** “Create free account”
- **Dismiss:** “Maybe later”
- **Frequency:** Once per event per session; do not repeatedly interrupt after dismissal.
- **Mobile:** Bottom sheet or centered dialog with a large close target; preserve event context on CTA.
- **Expected rate:** Measure modal-open → registration-start and registration-complete; no forecast until baseline.

### 3. Onsale-calendar reminder prompt

- **Trigger:** After a user has viewed at least two onsale rows or reaches 60% scroll on `/onsales`.
- **Headline:** “Keep your onsale dates in one place”
- **Body:** “Save events to your watchlist and subscribe for onsale and presale updates.”
- **CTA:** “Save an event” and a secondary “Subscribe” path.
- **Frequency:** Once every 14 days per browser; suppress for signed-in users with a non-empty watchlist.
- **Mobile:** Inline card after the event list, not an exit-intent overlay.
- **Expected rate:** Measure save and subscribe separately.

## Do not ship

- No price-alert popup, target-price prompt, “when this drops” CTA, or return-visitor claim about changed prices.
- No exit-intent message that implies TicketScan can monitor prices or tell users when to buy.
- No “X users tracking this event” social proof unless it is a verified, privacy-safe count of saved-event actions and is clearly labeled.

## Frequency and governance

- Maintain a single-interruption rule: never show two modals in the same session.
- Suppress all capture prompts after successful subscription or account creation.
- Record `popup_impression`, `popup_cta_click`, `popup_dismiss`, `newsletter_subscribe`, and `signup_start` without sending email addresses or tokens.
- Review mobile dismissal rate separately; a high dismissal rate is a usability signal, not permission to increase frequency.
