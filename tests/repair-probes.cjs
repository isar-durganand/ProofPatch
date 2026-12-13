// Execute the patched function, not the existing candidate.
const assert = require('node:assert/strict');
const checkout = require(process.argv[2]);
let count = 0;
for (const initial of [0, 105, 320000, 999999]) {
  for (const rate of [0, 1, 5, 10, 17, 50, 100]) {
    for (let current = 0; current <= 2000; current++) {
      const expected = current - Math.floor((current * rate + 50) / 100);
      assert.equal(checkout({current,initial,rate}),expected);
      count++;
    }
  }
}
console.log(count);
