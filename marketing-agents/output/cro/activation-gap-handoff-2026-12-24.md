# CRO Handoff — Activation Gap — 2026-12-24

The last-seven-day cohort is **2 users**, and **0** have zero saved events.
Activation rate is therefore **100.0%** for this cohort. Overall, **123 of
284 users (43.3%)** have no saved event, which is the larger onboarding
opportunity but cannot be classified as churn without visit data.

Recommended experiment: update the empty watchlist state and first-save
confirmation with concrete ownership framing:

> Your watchlist is empty — save an event to keep the date, venue, onsale timing, and official buying links handy.

After save:

> Saved to **your watchlist**: {{event_name}} at {{venue}} on {{event_date}}. Review the event details, venue guide, onsale timing, and official places to buy whenever you’re ready. You can remove it anytime.

Measure `signup_complete`, `event_search`, `watchlist_add`, `watchlist_view`,
and `outbound_ticket_click`; compare first-save completion and seven-day return
against the current copy.
