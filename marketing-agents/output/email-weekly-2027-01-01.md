# TicketScan Email Marketing — Weekly Report

**Date:** 2027-01-01  
**Prepared for:** Agent 5 / Email Marketing  
**Source window:** Live production admin API checked 2027-01-01; event listings checked 2027-01-01.

## Executive summary

The email program has no performance data to optimize yet. The admin drip endpoint returned an empty stats array and 20 pending users; the current five-email drip has recorded zero sends. The active newsletter list is 8 subscribers, with no open, click, bounce, or unsubscribe fields exposed by the current admin endpoints.

The existing drip copy also contains product claims that are currently not publishable: price tracking, price-drop alerts, target-price alerts, price comparisons, and TicketScan price statistics. The copy below replaces those claims with what is currently true: event discovery, onsale/presale information, venue guides, outbound seller links, and general ticket-buying guidance.

## 1. Drip sequence performance and optimization

| Email | Scheduled day | Sends recorded | Open rate | CTR | Conversions | Status |
|---|---:|---:|---:|---:|---:|---|
| 1 | Day 3 | 0 | Not available | Not available | Not available | No sends recorded |
| 2 | Day 7 | 0 | Not available | Not available | Not available | No sends recorded |
| 3 | Day 14 | 0 | Not available | Not available | Not available | No sends recorded |
| 4 | Day 21 | 0 | Not available | Not available | Not available | No sends recorded |
| 5 | Day 30 | 0 | Not available | Not available | Not available | No sends recorded |

**Weakest performer:** cannot be determined empirically because every email has zero recorded sends. The provisional optimization target is Email 3 (Day 14), because its current template makes the most direct unsupported claims about live price comparison and includes a fabricated example. Do not call it a performance winner or loser until sends and events are instrumented.

### Subject line test for replacement Email 3

1. **The ticket-buying check most people skip** — recommended
2. **Before you buy: check these 3 ticket details**
3. **Same event, different checkout experience**

### Optimized Email 3 — ready for code update

**Send timing:** Day 14 after registration; only after the drip bridge is confirmed to send successfully.  
**Preview:** A quick checklist for finding the right event and avoiding checkout surprises.

Subject: The ticket-buying check most people skip

Hi {{first_name}},

The event is only half the decision. Before you buy, take one minute to confirm that you have the right date, venue, section, and final checkout total.

Here is the simple checklist:

1. Confirm the event date and start time, including the time zone.
2. Check the venue guide so you know what the section and sightline are like.
3. Follow the seller link and review the all-in total, including fees.
4. Make sure the listing is for the exact event and date you intended.
5. Read the seller's delivery, refund, and buyer-protection terms before paying.

TicketScan helps you find events, onsale details, and venue information in one place. You can save an event to your watchlist so it is easy to revisit while you make your decision.

CTA: Find an event to revisit → https://www.ticketscan.io/dashboard

Ticket tip: A low headline price is not necessarily the lowest checkout total. Compare the complete total and the seller's protections before you pay.

— TicketScan

**Personalization fields:** first name; city, if available; the user's saved event name and venue, if present. Do not personalize with price, target-price, “savings,” or alert status.

## 2. Newsletter — ready for send

**Subject:** New year, new seats: 4 events to put on your 2027 calendar  
**Preview text:** Start the year with fresh event listings, onsale details, and venue tips.

### This Week in Tickets

The new year opens with a busy first week across basketball, football, college sports, and live entertainment. TicketScan's event search currently surfaces listings and seller links so you can confirm the date, venue, availability, and checkout terms before buying.

### Hot Events This Week

- **Chick-fil-A Peach Bowl — January 1, Mercedes-Benz Stadium, Atlanta**  
  Start the year with a major bowl game at one of Atlanta's signature venues. [View the listing →](https://www.ticketmaster.com/chickfila-peach-bowl-atlanta-georgia-01-01-2027/event/0E006488D249FBEE)

- **Atlanta Hawks vs. Dallas Mavericks — January 2, State Farm Arena**  
  A Saturday-night NBA matchup with a downtown arena setting. [View the listing →](https://www.ticketmaster.com/atlanta-hawks-vs-dallas-mavericks-atlanta-georgia-01-02-2027/event/0E006505927D52B2)

- **Atlanta Falcons vs. New Orleans Saints — January 3, Mercedes-Benz Stadium**  
  Check the event details, venue information, and seller terms before checkout. [View the listing →](https://www.ticketmaster.com/atlanta-falcons-v-new-orleans-saints-atlanta-georgia-01-03-2027/event/0E00647F8E2A6E1A)

- **Georgia Tech Yellow Jackets vs. Miami Hurricanes — January 5, McCamish Pavilion**  
  A midweek college basketball option for Atlanta fans. [View the listing →](https://www.ticketmaster.com/event/Z7r9jZ1AAvPu0)

Listings and availability can change. Confirm the event date, ticket delivery method, fees, and buyer protections on the seller's checkout page.

### Ticket Tip of the Week

Check the complete checkout total—not just the first number you see. Also verify the section, event date, delivery method, refund policy, and buyer-protection terms before placing an order.

### World Cup 2026 Update

The 2026 FIFA World Cup is now a past tournament as of January 1, 2027, so this newsletter should not present a countdown or active ticket-sales update. Keep the [World Cup 2026 hub](https://www.ticketscan.io/world-cup-2026) available as an evergreen reference for host-venue guides, seating sections, capacities, and travel-oriented venue tips. Retire this block from future newsletters unless there is a clearly sourced post-tournament story.

### From the Blog

**[Best Time to Buy Concert Tickets: A Practical Guide](https://www.ticketscan.io/blog/best-time-to-buy-concert-tickets)**  
Use onsale and presale details, compare the complete checkout total, and choose a seat and timing that fit your budget. The guide also covers small venues, limited dates, and how to think about weekday shows without promising a guaranteed deal.

---

TicketScan.io · [Unsubscribe](https://www.ticketscan.io/api/newsletter/unsubscribe) · [Browse events](https://www.ticketscan.io/dashboard)

## 3. New sequence: Post-signup activation

**Audience:** Registered users who have no saved event 24 hours after signup.  
**Why this sequence:** It maps to a real product action that remains available and avoids claims about price tracking or alerts.

### Trigger logic

- Enter 24 hours after account creation if the user has zero watchlist rows.
- Exit immediately after the user saves an event.
- Suppress if the account has unsubscribed or hard-bounced.
- Do not send more than one activation email in a 24-hour period.
- Require delivery/open/click instrumentation before judging performance.

### Email 1 — Day 1

**Subject:** Start with one event you actually want to attend  
**Preview:** Save an event so its date, venue, and onsale details are easy to revisit.

Hi {{first_name}},

Your TicketScan account is ready. The fastest way to make it useful is to save one event you are considering.

Search by city, team, artist, or venue. Open an event to review the date, venue, onsale details, and available seller links. Then choose “Add to Watchlist” so you can find it again without starting over.

CTA: Find an event → https://www.ticketscan.io/dashboard

**Primary metric:** first saved event within 48 hours.  
**Secondary metrics:** dashboard click-through; event detail click-through.

### Email 2 — Day 3

**Subject:** Your 60-second ticket checklist  
**Preview:** Confirm the details that matter before you choose a listing.

Hi {{first_name}},

Before buying any ticket, check these five details:

- Is the date and start time correct?
- Is the venue the one you expected?
- What does the seating section look like?
- What is the complete checkout total after fees?
- What are the delivery, refund, and buyer-protection terms?

TicketScan can help you find the event and the relevant venue guide. The final seller page is the source of truth for availability and checkout terms.

CTA: Browse events → https://www.ticketscan.io/dashboard

**Primary metric:** saved event or event-detail return visit.  
**Secondary metrics:** venue-guide click; outbound seller click.

### Email 3 — Day 7

**Subject:** A better way to plan your next night out  
**Preview:** Use event details and venue guidance to make a confident plan.

Hi {{first_name}},

Planning around a live event is easier when the practical details are in one place. Revisit your saved event, confirm the onsale or presale window, look up the venue sections, and check the seller's final terms before you decide.

If your plans changed, remove the old event and save a new one. Your watchlist is there to keep the shortlist tidy—not to make the decision for you.

CTA: Review your watchlist → https://www.ticketscan.io/watchlist

**Primary metric:** watchlist revisit within 7 days.  
**Secondary metrics:** event update/removal; outbound seller click; unsubscribe rate.

## 4. List health and segmentation

| Segment | Size | Confidence | Notes |
|---|---:|---|---|
| Active newsletter subscribers | 8 | High | Live admin endpoint; all 8 rows are active. |
| Newsletter subscribers by source | 8 total | High | 4 site-footer, 1 onsales, 1 homepage, 1 test, 1 api-test. |
| Registered users | 285 | High | Live admin stats. |
| Saved-event rows | 265 | High | These are watchlist rows, not proof of price tracking. |
| Users with one or more saved events | Not exposed | — | Needs a per-user aggregate endpoint/query. |
| Opened in last 30 days | Not available | — | No open-event data in the API. |
| At-risk, no opens 30–60 days | Not available | — | No open-event data in the API. |
| Dormant, no opens 60+ days | Not available | — | No open-event data in the API. |
| World Cup interested | Not available | — | No reliable visitor/source cohort; no wc-prefixed subscriber source was returned. |
| High-value users | Not available | — | Needs per-user saved-event and outbound-click aggregates. |

### Recommendations

1. Remove or quarantine the test and api-test subscriber rows before any real blast; confirm they are not owned addresses first. This report does not delete them.
2. Add delivery, bounce, open, click, unsubscribe, and outbound-seller-click events before calculating email performance.
3. Fix the drip bridge and run a controlled test with one internal address before sending to the 20 pending users.
4. Add a per-user saved-event aggregate and a source/cohort report so activation and high-value segments can be computed.
5. Do not infer engagement from signup age. A pending user is not necessarily inactive.

## 5. Handoffs

- **Content Agent (Agent 1):** No lead magnet delivery request this week. Proposed lead magnet for a later test: “The Live Event Ticket Checkout Checklist,” covering date/time, venue section, fees, delivery, refunds, and buyer protection. It must not promise price alerts or savings.
- **CRO Agent (Agent 6):** Audit the signup-to-first-saved-event path. The key missing measurement is signup_completed → event_viewed → watchlist_added → outbound_seller_click.
- **Growth Agent (Agent 8):** Investigate the zero-send drip backlog and define a win-back audience only after opens and activity events exist. Do not build win-back copy around “prices dropped.”

## Verification notes

- Live admin stats: 285 users, 265 saved-event rows, 36 favorites, 8 active subscribers, 0 active alerts, 0 triggered alerts.
- Live drip stats: empty send stats, 20 pending users, five-email schedule returned.
- Live newsletter endpoint: 8 active subscriber rows.
- Live event search returned the four event listings linked above on 2027-01-01.
- Public-copy scan completed after writing: no prohibited product claims are used in the newsletter or replacement sequences.

