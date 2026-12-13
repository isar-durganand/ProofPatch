// All prices in paise. These are the actual functions shown in the diff.
const discount = (amount, rate) => Math.round(amount * rate / 100);
function original(cart) {
  return cart.current - discount(cart.initial, cart.rate);
}
function candidate(cart) {
  return cart.current - discount(cart.current, cart.rate);
}
function shortcut(cart) {
  return 216000;
}

const cases = [
  ['Remove the speaker', 320000, 240000, 10, 216000],
  ['Remove the headphones', 320000, 80000, 10, 72000],
  ['Change quantity', 320000, 560000, 10, 504000],
  ['Keep both items', 320000, 320000, 10, 288000],
  ['Empty the basket', 320000, 0, 10, 0],
  ['Skip the coupon', 320000, 240000, 0, 240000],
  ['Round half a paisa', 105, 105, 10, 94]
];
function verify(index = 0, fix = candidate) {
  const tests = cases.map(([name, initial, current, rate, expected]) => {
    const cart = Object.freeze({initial, current, rate});
    const before = original(cart);
    const after = fix(cart);
    return {name, cart, expected, before, after, pass: after === expected};
  });
  const target = tests[index];
  const reproduced = target.before !== target.expected;
  return {
    index, tests, reproduced,
    verified: reproduced && tests.every(test => test.pass),
    removed: original.toString().split('\n')[1].trim(),
    added: fix.toString().split('\n')[1].trim()
  };
}
if (typeof module !== 'undefined') module.exports = {verify, original, candidate, shortcut};
