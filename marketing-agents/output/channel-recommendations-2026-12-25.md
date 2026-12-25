# Channel Recommendations — 2026-12-25

These are internal operating recommendations. They are not public copy.

## Content

- Build `/compare/ticketscan-vs-seatgeek` from the attached spec.
- Publish venue-specific utility: named sections, capacity, access, event timing, and practical tips.
- Use general fee literacy, delivery-method checks, cancellation terms, and speculative-listing warnings. Do not use TicketScan price statistics or alert CTAs.

## SEO / GEO

- Make event and venue pages fact-rich and crawlable: date/time, onsale/presale details, capacity, sections, access, and FAQs.
- Add structured internal links from city/category pages to venue guides and event-timing pages.
- Watch SeatGeek’s AI distribution across ChatGPT, Google, Spotify, and Ask SeatGeek; improve factual retrieval rather than imitating marketplace checkout.
- Remove or repair campaign links to `/onsale` until its live route is verified.

## Paid

- Do not judge CPA or ROAS this week; no attribution or conversion data exists.
- If spend continues, require a strict UTM convention and landing-page QA before launch.
- Pause any creative that implies live TicketScan prices, price history, price alerts, or buy-timing advice.

## Email

- Treat drip performance as unmeasured: 0 reported sends and 20 pending users indicate an operational/reporting problem.
- Repair SMTP/cron observability before optimizing subject lines or open rates.
- Rewrite future lifecycle content around saved events, onsale/presale dates, and venue planning.

## CRO

- Prioritize the 123 registered/no-save cohort with a single “find and save an event” action.
- Add one clear factual CTA to event and venue pages.
- Instrument successful signup, watchlist add, onsale CTA, and seller outbound click.

## Growth / Retention

- Define activation as first successful saved event.
- Add a second-session metric once session telemetry exists.
- Use saved-event organization and event-timing reminders as retention utilities; do not use price-alert framing.

## Engineering / Analytics

- P0: typed conversion events and UTM persistence.
- P1: daily aggregate endpoint, activity pagination, and drip-health reporting.
- Validate the event contract in GTM Preview/Tag Assistant before using funnel or channel performance in planning.
