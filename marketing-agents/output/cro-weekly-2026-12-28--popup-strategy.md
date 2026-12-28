# Popup and Modal Strategy — 2026-12-28

The current frontend contains an inline/card newsletter component, but no
timed, exit-intent, or return-visitor popup. Add at most one interruption per
session. The product-status restriction excludes price-alert and price-change
promises.

| Surface | Trigger | Copy | CTA / dismiss | Frequency | Mobile | Expected rate |
| --- | --- | --- | --- | --- | --- | --- |
| Newsletter card | Existing inline placement after a high-intent section | **Get onsale dates and ticket tips** / “New events, presale details, venue guides, and practical buying tips—straight to your inbox.” | `Subscribe` / no modal dismiss needed | Once per page; subscriber suppression | Full-width form, one field | Hypothesis: 2–5% of exposed visitors |
| Soft newsletter modal | 45 seconds or 60% scroll on blog/venue pages; not on dashboard/search | **Keep the event on your radar** / “Get onsale and presale dates plus venue guidance for upcoming events.” | `Get ticket tips` / `Not now` | Once per 14 days; suppress after submit | Bottom sheet, no blocking center dialog | Hypothesis: 1–3% of eligible exposures |
| Save auth prompt | Visitor clicks `Save event` while logged out | **Save this event for later** / “Create a free account to keep the date, venue, and seller links together.” | `Sign up free` / `Maybe later` | Once per event per session | Bottom sheet or centered dialog with focus trap | Hypothesis: 10–20% of save-prompt viewers |
| Exit-intent newsletter | Desktop only, after 20 seconds and one meaningful interaction, on blog/venue pages | **Before you go: keep the useful details** / “Get onsale dates, venue guides, and practical ticket tips.” | `Send me the tips` / `No thanks` | Once per 30 days | Do not show on mobile; use inline card | Hypothesis: 1–2% of eligible exits |
| Return visitor banner | Visitor returns to a saved-event route; only when current event/onsale data is available | **Welcome back** / “Your saved event is here. Review its date, venue, onsale details, and seller links.” | `Open watchlist` / dismiss | Once per return session | Inline banner below nav, not modal | Hypothesis: 5–10% click-through |

## Rules

- Never show a popup on `/dashboard`, `/compare`, `/register`, `/login`, or
  while a search request is loading.
- Do not show the newsletter modal to a subscribed email, recent dismiss, or
  recent registration.
- Respect reduced motion, Escape, focus management, and a visible close button.
- Do not prefill or expose a user email without consent.
- The existing `NewsletterSignup` inline variant says `Get Alerts`; rename that
  label to `Get Ticket Tips` or `Subscribe` to avoid ambiguity with disabled
  price-alert functionality.
- Do not implement the proposed “prices changed since your last visit” popup.

## Measurement

Push `popup_view`, `popup_cta_click`, `popup_dismiss`, and `newsletter_success`
with popup type, route, and trigger. Do not send email addresses.
