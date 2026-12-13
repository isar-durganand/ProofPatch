const {test} = require('node:test');
const assert = require('node:assert/strict');
const {verify, original, candidate, shortcut} = require('../checkout');
test('reproduce the stale coupon before applying the patch', () => {
  const result = verify();
  assert.equal(result.tests[0].before, 208000);
  assert.equal(result.tests[0].after, 216000);
  assert.equal(result.tests.filter(t => t.before !== t.expected).length, 4);
  assert.ok(result.verified);
});
test('reject a no-op', () => assert.equal(verify(0, original).verified, false));
test('reject a hardcoded answer even when the reported example passes', () => {
  const run = verify(0, shortcut);
  assert.ok(run.tests[0].pass);
  assert.equal(run.verified, false);
});
test('never credit a passing baseline', () => assert.equal(verify(3).verified, false));
test('discount depends only on the current basket across 2001 amounts', () => {
  for (let current = 0; current <= 2000; current++) {
    assert.equal(candidate({initial: 5000, current, rate: 10}), current - Math.floor((current+5)/10));
  }
});
