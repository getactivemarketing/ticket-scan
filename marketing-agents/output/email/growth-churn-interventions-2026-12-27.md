# Growth Churn Interventions — 2026-12-27

## Status

**Drafted, not sent.** There is no supported win-back send endpoint, no last-visit field, and the drip campaign reports zero recorded sends. Do not bulk-send these drafts until eligibility and the delivery path are verified.

The live API has no measurable 7–10 day, 10–14 day, or 14+ day visit cohorts today. Fill personalization fields only from current watchlist rows at send time.

## Tier 1 — Gentle nudge (7–10 days since last visit)

**Subject:** Still deciding on {{event_name}}?

**Timing:** Next local-time weekday evening after visit eligibility and send-path verification.

**Body:**

> You saved **{{event_name}}** at **{{venue}}** to your TicketScan watchlist. The useful next step is still there: check the event page for onsale details, venue sections, and links to the relevant ticket sellers.
>
> Ticket-buying sanity check: compare the all-in total, confirm the date and venue, and be suspicious of listings that are “too good to be true.”
>
> **Open your watchlist →** https://www.ticketscan.io/watchlist

## Tier 2 — Value reminder (10–14 days since last visit)

**Subject:** Your saved events are still one click away

**Timing:** Next local-time weekday evening; cap at one send per seven days.

**Body:**

> You have **{{watchlist_count}}** saved event{{plural}} in TicketScan. We can help you revisit the practical details: onsale and presale timing, venue seating sections, capacity, and where to buy.
>
> Pick the event you care about most and check its page before tickets get complicated.
>
> **Review your saved events →** https://www.ticketscan.io/watchlist

## Tier 3 — Win-back (14+ days since last visit)

**Subject:** We saved your seat in the audience (figuratively)

**Timing:** One local-time weekday evening; suppress for 30 days after send.

**Body:**

> You saved **{{watchlist_count}}** event{{plural}} and then disappeared into the ticketing wilderness. Fair enough — life is busy, fees are weird, and “section 214” is not a personality.
>
> Come back when you’re ready: TicketScan can surface event details, onsale timing, venue guides, and links to buy from the relevant ticket sellers.
>
> **See your watchlist →** https://www.ticketscan.io/watchlist

## Send guardrails

- Do not personalize with price changes, price history, target prices, alerts, “buy now,” or “we’ll tell you when it drops.”
- Suppress users with no current saved event unless the message is rewritten as a general reactivation note.
- Verify unsubscribe status immediately before sending.
- Add delivery, open, click, and unsubscribe events before evaluating retention impact.
