# Psychology Optimization — 2026-12-01

## Principle

Endowment effect, reinforced by commitment and consistency.

## Touchpoint

The confirmation state after a user saves an event, plus the returning-user dashboard.

## Exact change

Replace a generic success message with:

> Saved to **your ticket list**: {{event_name}} on {{event_date}} at {{venue}}. Review onsale timing, venue tips, and purchase links whenever you’re ready.

Use **Review your saved event** as the primary CTA and **Find another event** as the secondary CTA. Add “You can remove it anytime.”

## Why this fits the current product

It gives the saved event a sense of ownership while describing only working value: event details, onsale timing, venue information, and outbound purchase links. It does not rely on unavailable price data or alert functionality.

## Expected impact and test

Hypothesis: clearer ownership language will increase first-save completion and repeat list reviews. Measure signup → first save, first save → list review, outbound purchase-link clicks, and seven-day return. The current activity endpoint cannot measure these funnel events, so instrumentation is a prerequisite to judging lift.
