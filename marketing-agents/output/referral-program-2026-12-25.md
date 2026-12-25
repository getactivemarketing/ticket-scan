# TicketScan Referral Program — Design Draft — 2026-12-25

## Recommendation

Run a 10% invite-only beta only after first-party signup, first-save, referral, and seller-click events are verified. Qualify a referral only after a new user creates an account and saves one event.

## Mechanic

- Share link: `https://www.ticketscan.io/?ref=[CODE]`.
- Persist first-touch referral and UTM values through signup for 30 days.
- Attribute the referee server-side; never trust a client-provided referrer ID.
- Qualify after verified signup plus first saved event.
- Reject self-referrals, duplicate accounts, rapid suspicious bursts, and deleted or reversed accounts.

## Reward

- 1 qualified referral: Scout badge and confirmation.
- 3 qualified referrals: early access to a future discovery or venue-guide feature.
- 10 qualified referrals: founding-community recognition and priority feedback access.

Do not promise cash, gift cards, discounts, price history, alerts, predictions, or price reports. Publish eligibility, expiration, abuse, and privacy terms before launch.

## MVP implementation

Database: `referrals(id, referrer_id, referee_id, code, status, created_at, qualified_at, utm_source, utm_medium, utm_campaign)` with unique code, one qualification per referee, and an audit trail for status changes.

API: `POST /api/referral/create`, `GET /api/referral/stats`, and an internal idempotent qualification action triggered after confirmed first save.

UI: authenticated referral card, copy-link button, email/WhatsApp/X share options, qualified-count progress, and clear terms. Do not make sharing a prerequisite for discovery or saving.

## Pilot metrics

Measure share rate, referred visits, signup conversion, first-save conversion, qualification conversion, fraud rate, 14-day return rate, and seller-click rate. Define viral coefficient as qualified invites per exposed user multiplied by referred signup-to-qualification conversion. Initial directional target: greater than 0.30, after enough volume exists to interpret it.

## Launch gate

Do not expose rewards until attribution is server-side, idempotent, self-referral-resistant, and reconciled against signup and watchlist rows. Add a kill switch and manual review queue before inviting users.

