# Churn Intervention Drafts — 2026-12-10

## Status

Copy design only. Do not send. The production API exposes no last-seen/login field, no lifecycle-email queue, no suppression decision endpoint, and no delivery/open/click telemetry. The product-status restriction also rules out price changes, price drops, price history, alerts, and savings claims.

## Eligibility gate

Before sending, require: a measured inactivity event; active marketing consent; no unsubscribe, hard bounce, complaint, or recent return; and a saved event or prior event view. Suppress immediately if the user returns or unsubscribes. Personalize only with the saved event’s name, date, venue, onsale information, venue-guide facts, and outbound ticket links.

## Tier 1 — Gentle nudge, 7–10 days inactive

**Subject:** Your saved event is still here

**Preview:** Reopen the date, venue details, and ticket links you saved.

**Body:**

Hi {{first_name}},

Your saved event, **{{event_name}}**, is still in TicketScan. Reopen it to confirm the event date, venue, onsale timing, and the available places to continue your ticket search.

Before checkout, compare the all-in total and read the listing details. Ticket pages have a talent for hiding the boring-but-expensive bits.

**CTA:** Open my saved events

**Recommended timing:** 10:00 a.m. recipient local time, subject to consent and suppression checks.

## Tier 2 — Value reminder, 10–14 days inactive

**Subject:** A quicker way back to your ticket plans

**Preview:** Your saved events keep the practical details in one place.

**Body:**

Hi {{first_name}},

You saved **{{event_name}}** at **{{venue}}**. TicketScan keeps the date, venue context, onsale details, and outbound ticket links together so you do not have to reconstruct the search from scratch.

If you are still planning to go, check the event page and compare the final all-in price before buying. If your plans changed, you can leave your saved-events list alone—or unsubscribe below.

**CTA:** Review my saved events

**Recommended timing:** 10:00 a.m. recipient local time, after Tier 1 suppression and return checks.

## Tier 3 — Win-back, 14+ days inactive

**Subject:** We kept your ticket plans handy

**Preview:** Come back when you are ready; your saved events are still organized.

**Body:**

Hi {{first_name}},

We have kept **{{event_name}}** and your other saved events in one place. When you are ready, reopen the list to check dates, venues, seating information, onsale timing, and where to continue your purchase.

No hard feelings if the plan changed. If TicketScan is not useful right now, unsubscribe below.

**CTA:** View my saved events

**Recommended timing:** 10:00 a.m. recipient local time, with a final suppression check.

## Measurement plan

Track delivery, bounce, complaint, unsubscribe, CTA click, return session within 7 days, saved-event view, venue-guide view, and onsale/ticket-link click by cohort. Do not call the sequence successful from opens alone.
