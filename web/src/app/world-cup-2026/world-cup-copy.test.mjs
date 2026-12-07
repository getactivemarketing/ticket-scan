import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';

test('World Cup venue pages do not publish unsupported price or alert claims', async () => {
  const source = await readFile(new URL('./[stadium]/page.tsx', import.meta.url), 'utf8');

  assert.doesNotMatch(source, /section\.priceRange|priceCurrency|AggregateOffer/);
  assert.doesNotMatch(source, /price alert|Estimated range|Seating & Pricing/i);
});
