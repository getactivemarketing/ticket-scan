# TicketScan Referral Program — Design Draft — 2026-12-18

## Recommendation

Run a small invite-only beta after funnel instrumentation is live. The qualifying action is not signup alone: a referred user must verify the account and save one event.

## Mechanic

- Share link: `ticketscan.io/?ref=[CODE]`.
- Persist first-touch referral and UTM values through signup for 30 days.
- Qualify only after verified signup plus first saved event.
- Reject self-referrals, duplicate accounts, rapid suspicious bursts, and reversed/deleted accounts.

## Reward

- 1 qualified referral: Scout badge and confirmation.
- 3 qualified referrals: early access to a future discovery or venue-guide feature.
- 10 qualified referrals: founding-community recognition and priority feedback access.

Do not promise price history, alerts, predictions, savings, cash, gift cards, or discounts.

## MVP implementation

Database: `referrals(id, referrer_id, referee_id, code, status, created_at, qualified_at, utm_source, utm_medium, utm_campaign)` with unique code and one qualification per referee.

API: `POST /api/referral/create`, `GET /api/referral/stats`, and an internal idempotent qualification endpoint. The server derives the referrer from the authenticated account.

UI: authenticated referral card, copy-link button, email/WhatsApp/X share options, qualified-count progress, and clear eligibility terms.

## Pilot metrics

Expose to 10% of users with at least two saved events for two weeks. Measure share rate, referred visits, signup conversion, qualification conversion, fraud rate, and 30-day return rate. Initial viral-coefficient target: >0.30, defined as average qualified invites per exposed user multiplied by referred signup-to-qualification conversion.
