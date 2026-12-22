import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';

test('World Cup venue pages do not publish unsupported price or alert claims', async () => {
  const source = await readFile(new URL('./[stadium]/page.tsx', import.meta.url), 'utf8');

  assert.doesNotMatch(source, /section\.priceRange|priceCurrency|AggregateOffer/);
  assert.doesNotMatch(source, /price alert|Estimated range|Seating & Pricing/i);
  assert.doesNotMatch(source, /Get Onsale Alerts|we(?:'|&apos;)ll tell you when/i);
});

test('Completed World Cup hub does not promote past onsale alerts', async () => {
  const source = await readFile(new URL('./page.tsx', import.meta.url), 'utf8');

  assert.doesNotMatch(source, /Set Onsale Alerts|we(?:'|&apos;)ll email you when/i);
});

test('Shared newsletter footer does not promote a completed event alert', async () => {
  const source = await readFile(new URL('../../components/NewsletterSignup.tsx', import.meta.url), 'utf8');

  assert.doesNotMatch(source, /Get Onsale Alerts|Hear the moment tickets go on sale/i);
});
