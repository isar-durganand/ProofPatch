// The shipping checkout is independent of the frozen laboratory baseline.
const releaseCheckout = (() => {
const discount = (amount, rate) => Math.round(amount * rate / 100);
function original(cart) {
  return cart.current - discount(cart.initial, cart.rate);
}
return original;
})();
if (typeof module !== 'undefined') module.exports = releaseCheckout;
