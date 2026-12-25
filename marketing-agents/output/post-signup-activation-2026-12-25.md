# Post-signup Activation Sequence — 2026-12-25

**Status:** Copy and logic proposal; not deployed or sent.

## Audience and trigger

- **Entry:** Registered user has no `watchlist` row 24 hours after account creation and has valid lifecycle-email consent.
- **Exit:** User adds a watchlist item, unsubscribes, hard-bounces, complains, deletes the account, or receives all three messages.
- **Suppression:** Exclude unverified addresses, unsubscribed/bounced/complaint-suppressed recipients, and anyone sent the same sequence number already.
- **Primary success metric:** Signup → first watchlist add within seven days of Email 1.
- **Secondary metrics:** Delivery rate, unique dashboard click rate, event-detail views, watchlist-add rate, outbound seller-link clicks, unsubscribe rate, bounce rate, and complaint rate.

## Email 1 — Day 1: Start with one event

**Subject A:** Start with one event you care about  
**Subject B:** Your next ticket search starts here  
**Subject C:** Find the event you already have in mind  

**Preview:** Search by city, team, artist, or venue and save the details for later.

```text
Hi {{first_name}},

The fastest way to make TicketScan useful is to start with one real event: a game, concert, show, or venue you already have in mind.

Search by city, team, artist, or venue. When you find the right listing, add it to your watchlist so the date, venue, and event details are easy to revisit.

[Find an event →](https://www.ticketscan.io/dashboard)

— The TicketScan Team

If you no longer want these emails, {{unsubscribe_link}}.
```

## Email 2 — Day 3: Make the details easy to revisit

**Subject:** Keep your event details in one place  
**Preview:** Your watchlist is a simple shortcut back to the events you are considering.

```text
Hi {{first_name}},

Still deciding? Add the event to your TicketScan watchlist. It keeps the date and venue close at hand and gives you a quick path back to the event page and seller links.

Before buying, check the date, delivery method, buyer-protection terms, and final all-in total.

[Open your dashboard →](https://www.ticketscan.io/dashboard)

— The TicketScan Team

If you no longer want these emails, {{unsubscribe_link}}.
```

## Email 3 — Day 7: Use the venue guide before checkout

**Subject:** The section name can change the whole experience  
**Preview:** Check the venue guide before choosing between similar-looking seats.

```text
Hi {{first_name}},

Two listings can look similar until you check the building. TicketScan venue guides cover named sections, capacity, sightline notes, and arrival tips so you can make a more informed choice.

If you already know the venue, search it directly and save the event you are considering.

[Browse venue guides →](https://www.ticketscan.io/venues)

— The TicketScan Team

If you no longer want these emails, {{unsubscribe_link}}.
```

## Automation logic

Run once daily. Query users who meet the consent and no-watchlist conditions, select the next due message, verify suppression and idempotency immediately before sending, then write a send record with campaign ID and provider message ID. Stop future messages immediately after a successful watchlist-add event.

Do not use the existing broad drip runner until it supports consent, suppression, unsubscribe, bounce/complaint handling, and recipient-level delivery records.
