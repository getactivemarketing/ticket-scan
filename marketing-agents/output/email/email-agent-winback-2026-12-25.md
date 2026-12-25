# Email Agent Handoff — Win-back and Re-engagement — 2026-12-25

No send was queued. The growth check found no verified inactive-user segment,
and the production API exposes no lifecycle-email queue or delivery and
suppression audit.

Use the three approved drafts in
[growth-churn-interventions-2026-12-25.md](../growth-churn-interventions-2026-12-25.md)
after engineering adds a reliable `last_seen_at` signal and an idempotent,
consent-aware send path.

Copy constraints for implementation:

- Keep the message about saved events, event details, venue guides, onsale timing, and official buying links.
- Do not mention price tracking, price history, price changes, price-drop alerts, target prices, or buy/wait recommendations.
- Do not send the legacy drip campaign until its unavailable-feature claims are rewritten and delivery is verified.
- Measure delivery, opens, clicks, bounces, complaints, unsubscribes, and reactivation before judging performance.
