# TicketScan Referral Program — 2026-12-04

## Recommendation

Run a small invite-only beta with users who have at least two saved events. The referral should help a friend plan an event, not imply access to unavailable price tools.

## Mechanic

- Share URL: `https://www.ticketscan.io/?ref={code}`
- Preserve first-touch referral and UTM values through signup for 30 days.
- Qualify a referral only after email verification and one saved event within 14 days.
- Credit each referee once; reject self-referrals and obvious duplicates.
- Share surfaces: copy link, email, native share, and event-page share. Do not add TikTok.

## Reward

- Referrer: TicketScan Scout badge and private qualified-referral count.
- New user: event-planning and venue-guide starter pack.
- Three qualified referrals: early access to a future discovery or venue-guide feature.

Avoid gift-card or cash rewards until abuse controls, attribution, and legal terms exist.

## Implementation

```sql
referrals (
  id, referrer_id, referee_id, code, status,
  landing_at, signup_at, qualified_at, created_at,
  UNIQUE (code), UNIQUE (referee_id)
)
```

Endpoints: `POST /api/referral/create`, `GET /api/referral/stats`, and an internal qualification job. All database writes must be parameterized. Track `referral_landing`, `referral_signup`, `referral_qualified`, and `referral_shared` without raw email addresses.

## Beta measurement

For the first 100 eligible users, measure share rate, landing-to-signup rate, signup-to-first-save rate, qualification rate, duplicate/self-referral rate, and 30-day return. Initial hypotheses: 8% share rate, 20% landing-to-signup, 35% referred-signup-to-first-save, and viral coefficient at least 0.10. These are targets, not current results.

## Suggested UI copy

**Share the event you’re planning**

Send a friend the event page so they can see the date, venue, onsale details, and ticket links too.

Button: **Share event**
