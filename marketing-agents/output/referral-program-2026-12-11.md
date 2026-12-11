# TicketScan Referral Program — Design Draft — 2026-12-11

## Recommendation

Run an invite-only beta after analytics instrumentation is live. The first reward should be status and product access, not cash or unavailable pricing features.

## Mechanic

- Referrer receives a share link: `ticketscan.io/?ref=[CODE]`.
- First-touch referral and UTM values persist through signup for 30 days.
- A referral qualifies only after a new account verifies email and saves one event; signup alone is not rewarded.
- Self-referrals, duplicate accounts, rapid suspicious bursts, and reversed accounts are rejected.

## Reward

- 1 qualified referral: Scout badge and thank-you confirmation.
- 3 qualified referrals: early access to a future discovery or venue-guide feature.
- 10 qualified referrals: founding-community recognition and priority feedback access.

Do not promise price history, alerts, predictions, discounts, gift cards, or cash until those benefits exist and have approved terms.

## MVP implementation

Database: `referrals(id, referrer_id, referee_id, code, status, created_at, qualified_at, utm_source, utm_medium, utm_campaign)` with unique code and a uniqueness rule preventing a referee from qualifying twice.

API: `POST /api/referral/create`, `GET /api/referral/stats`, and an internal idempotent qualification endpoint. Server derives the referrer from the authenticated account; clients never submit a trusted user ID.

UI: authenticated referral card, copy-link button, share sheet for email/WhatsApp/X, qualified-count progress, and plain-language fraud/eligibility terms.

## Pilot and metrics

Start with 10% of users who have at least two saved events for two weeks. Measure share rate, referred landing visits, signup conversion, qualified-referral conversion, fraud rate, and 30-day return rate. Initial target: viral coefficient above 0.30, defined as average qualified invites per exposed user multiplied by referred signup-to-qualification conversion. Do not scale on clicks alone.

