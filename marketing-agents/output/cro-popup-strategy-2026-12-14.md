# Popup and Modal Strategy — 2026-12-14

## Guardrail

Do not add a “price alert,” “when this drops,” price-change, or return-visitor
price popup. Those promises are unavailable. Popups should support event
discovery, onsale/presale dates, newsletter value, and recoverable watchlist
saves.

## Recommended surfaces

| Popup | Trigger | Copy | CTA / dismiss | Frequency | Mobile treatment | Expected conversion |
|---|---|---|---|---|---|---|
| Newsletter card/modal | Inline card on homepage and footer first. If a modal is retained, show after 45 seconds or 60% scroll, not immediately. | **Get upcoming onsale dates in your inbox**\n\nMonthly event discoveries, onsale/presale dates, venue guides, and practical ticket-buying tips. | `Get the updates` / `Not now` | Once per 30 days after dismiss; never show after subscribe. | Bottom sheet, full-width input, no more than two fields. | Baseline first; use 2–5% of eligible visitors as a planning range, not a forecast. |
| Anonymous save dialog | Immediately after an anonymous user clicks the save control. | **Save this event**\n\nCreate a free account to keep the date, venue, and seller details together. | `Sign Up Free` / `Maybe later` | Once per event per session. | Keep event name/date visible; large 44px actions. | Optimize for signup-start rate and pending-save completion, not raw clicks. |
| Exit-intent recovery | Only on dashboard/search after a user has submitted a search and has not saved or clicked a seller. | **Keep your event search organized**\n\nSave an event so its date, venue, and seller links are easy to revisit. | `Save an event` / `Continue browsing` | Once per session; cap at one per seven days after dismiss. | Use a non-blocking bottom sheet; avoid browser-style “wait” language. | Baseline first; target 1–3% of eligible sessions as a planning range. |
| Onsale reminder signup | User views a verified onsale/presale date and has not subscribed. | **Want upcoming onsale dates in your inbox?**\n\nGet event timing and ticket-buying tips from TicketScan. | `Subscribe free` / close | Once per event, then 30-day cap. | Inline card below the onsale detail instead of an interrupting modal. | Measure subscribe completion; do not estimate before baseline. |

## Remove or avoid

- price-alert popup on comparison pages;
- “set an alert before you go” exit intent;
- “prices changed since your last visit” return-visitor modal;
- urgency claims based on TicketScan price data;
- repeated modal prompts on the same session.

## Instrumentation

For every popup, record `popup_impression`, `popup_cta_click`, `popup_dismiss`,
and the downstream success event. Include popup ID, page path, device class, and
trigger type. Do not send email addresses or raw form values to GTM.

## Sequencing

1. Fix the anonymous save dialog to preserve pending event context.
2. Keep newsletter capture inline and measure it before adding an interruptive
   modal.
3. Add exit intent only after the first two surfaces have frequency caps and
   event reconciliation.
