# CRO Handoff — 2026-12-03

## Signal

The live admin API shows 1 signup in the rolling seven-day cohort and 0 saved events for that user. The cohort activation gap is therefore 1 of 1 (100%). The API cannot tell us whether the user searched, saw no relevant result, bounced, or misunderstood the save action.

## Recommendation

Use an endowment-effect prompt immediately after a successful search:

> Save this event so it’s ready when you are. We’ll keep the date, venue, onsale details, venue guidance, and official ticket links together in your saved events.

Primary CTA: **Save this event**

Empty state: **Your first saved event is one search away — try a team, artist, venue, or city.**

## Measurement

Instrument `search_completed`, `event_save_started`, `event_saved`, `signup_completed`, and `saved_events_opened`. Report signup-to-first-save conversion and first-session save rate. Do not use price-alert or price-change events while those features are unavailable.

## Handoff boundary

No user email or direct intervention is requested from CRO. This is a product-copy and instrumentation recommendation only.
