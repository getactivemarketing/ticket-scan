# Win-back Sequence Specification — 2026-12-11

## Status

Draft only. Do not send automatically. The system cannot currently identify 14-day inactivity or verify consent, delivery, opens, clicks, bounces, unsubscribes, or return visits.

## Audience gate

Only include a user when all are true: explicit lifecycle-email consent, verified address, no unsubscribe/bounce suppression, reliable `last_seen_at` older than 14 days, and no send in the last 30 days. Exclude users whose activity status is unknown.

## Sequence

### Email 1 — “Pick up where you left off”

Trigger: 14 days inactive, user has a saved event.

Copy angle: show the saved event, date, venue guide, onsale/presale details if available, and a link back to the event. No price or alert promise.

### Email 2 — “Find your next event”

Trigger: 4 days after Email 1, only if no return or click.

Copy angle: search by city, team, artist, or venue; link to a relevant discovery surface.

### Email 3 — “Make the venue part easier”

Trigger: 7 days after Email 2, only if still eligible.

Copy angle: venue sections, capacity, transit/arrival tips, and a link to a verified venue guide.

## Measurement

Persist campaign ID, send, delivery, open, click, unsubscribe, bounce, and return-visit events. Primary metric: qualified return visit within 7 days. Secondary: saved-event revisit, seller click, and unsubscribe rate. Stop the sequence on any return, unsubscribe, bounce, or account deletion.

