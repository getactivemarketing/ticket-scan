# TicketScan Referral Program — Weekly Design Update — 2027-01-01

## Status

Invite-only beta design is ready; public launch is blocked by missing signup, first-save, referral, seller-click, and fraud telemetry.

## Mechanic

- Link: `https://www.ticketscan.io/?ref=[CODE]`.
- Persist referral and UTM values through signup for 30 days.
- Qualify only after a server-confirmed signup and first saved event.
- One referee can qualify one referrer; attribution is immutable after qualification.
- Reject self-referrals, duplicate accounts, rapid bursts, and deleted accounts.

## Reward ladder

- 1 qualified referral: Scout badge.
- 3: early access to a future discovery or venue-guide feature.
- 10: founding-community recognition and priority feedback access.

No cash, gift cards, discounts, savings promises, or unavailable pricing features.

## Implementation specification

`referrals(id, referrer_id, referee_id, code, status, created_at, qualified_at, utm_source, utm_medium, utm_campaign)` with unique code, unique referee qualification, status history, and an internal review flag.

Endpoints: `POST /api/referral/create`, `GET /api/referral/stats`, and an internal idempotent qualification action after first-save success.

UI: authenticated referral card with copy link, share options, qualified count, progress milestones, and eligibility terms. Never gate event discovery or saving on sharing.

## Pilot metrics

Share rate, referred visits, referred signup rate, first-save qualification rate, fraud rate, 14-day return, and seller-click rate. Do not claim a viral coefficient until volume supports interpretation.

## Launch gate

Ship only after server-side attribution, reconciliation, self-referral protection, a kill switch, and manual review are tested.
