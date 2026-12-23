# Email Agent Handoff — Win-back Content — 2026-12-23

No emails were sent or queued today. The production API does not expose last-login/last-seen data, email engagement telemetry, or an admin queue endpoint. The compliant three-tier drafts are in [growth-churn-interventions-2026-12-23.md](../growth/growth-churn-interventions-2026-12-23.md).

Recommended sequence:

- Day 7–10 inactive: remind the user that a saved event keeps its date, venue, onsale timing, venue guidance, and official buying links handy.
- Day 10–14 inactive: summarize the count of saved events and invite a watchlist review.
- Day 14+ inactive: offer a simple return-or-clean-up choice, with a 30-day cooldown.

Required before launch:

- `last_seen_at` or equivalent privacy-safe activity timestamp
- Delivery, open, click, bounce, complaint, and unsubscribe events
- An idempotent lifecycle-email queue with consent and suppression checks
- Frequency caps and per-user campaign audit logging
- Drip copy rewritten or paused where it references unavailable functionality
