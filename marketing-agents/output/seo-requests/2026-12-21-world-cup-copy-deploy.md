# SEO request — deploy completed World Cup copy fix

## Priority

High. The live World Cup pages still promote onsale-alert behavior for a
completed tournament. This is stale UX and conflicts with the current product
status guardrails.

## Source changes ready

- `web/src/app/world-cup-2026/page.tsx`: replaces the expired “Set Onsale
  Alerts” tip with guide/archive copy.
- `web/src/app/world-cup-2026/[stadium]/page.tsx`: replaces the expired “Get
  Onsale Alerts” CTA with a venue-guide CTA.
- `web/src/app/world-cup-2026/world-cup-copy.test.mjs`: regression coverage for
  both stale phrases.

## Verification

`cd web && npm test` — 83 passed, 0 failed.

## Requested action

Deploy the current frontend through the normal approved workflow. After deploy,
fetch `/world-cup-2026` and all 16 host-venue URLs and confirm that the stale
onsale-alert phrases are absent from visible HTML, metadata, and JSON-LD.

Do not add price data, price-history claims, price-drop alerts, or buy/wait
recommendations as part of this deployment.
