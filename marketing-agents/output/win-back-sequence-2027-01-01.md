# Win-Back Sequence Specification — 2027-01-01

## Status

Draft only. Do not send automatically. TicketScan cannot currently identify 14-day inactivity or verify consent, delivery, opens, clicks, bounces, unsubscribes, or return visits.

## Audience gate

Include a user only when all are true: explicit lifecycle-email consent, verified address, no unsubscribe or hard-bounce suppression, reliable `last_seen_at` older than 14 days, and no send in the prior 30 days. Exclude unknown activity status.

## Sequence

### Email 1 — “Pick up where you left off”

Trigger: 14 days inactive; user has a saved event.

Show the saved event, date, venue guide, onsale/presale details when available, and a link back to the event.

### Email 2 — “Find your next event”

Trigger: four days after Email 1 if there is no return or click.

Link to discovery by city, team, artist, or venue.

### Email 3 — “Make the venue part easier”

Trigger: seven days after Email 2 if still eligible.

Highlight verified venue sections, capacity, and practical arrival guidance.

Stop on return, unsubscribe, bounce, or account deletion.

## Measurement

Persist campaign, send, delivery, open, click, unsubscribe, bounce, and return-visit events. Primary metric: qualified return within seven days. Secondary: saved-event revisit, venue-guide open, seller click, and unsubscribe rate.
