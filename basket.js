const catalog = [
  {name:'Orbit headphones', price:240000, color:'Graphite'},
  {name:'Pulse speaker', price:80000, color:'Sage'},
  {name:'Loop earbuds', price:120000, color:'Apricot'}
];
const instructions = {a:'Add', d:'Decrease', r:'Remove'};
function describeEvent(code) {
  if (code === 'c') return 'Apply SAVE10';
  if (code === 'x') return 'Remove SAVE10';
  return instructions[code[0]] + ' ' + catalog[Number(code[1])].name;
}
function basket(events) {
  if (!Array.isArray(events) || events.length > 100) throw Error('Reset after 100 actions.');
  const qty = catalog.map(() => 0);
  let current = 0, initial = 0, rate = 0;
  for (const event of events) {
    if (event === 'c' && current && !rate) {
      initial = current;
      rate = 10;
    } else if (event === 'x' && rate) {
      rate = 0;
      initial = 0;
    } else {
      if (typeof event !== 'string' || !/^[adr][012]$/.test(event)) throw Error('Unknown shopping action.');
      const id = Number(event[1]);
      if (event[0] !== 'a' && !qty[id]) throw Error('Item is missing.');
      qty[id] = event[0] === 'r' ? 0 : qty[id] + (event[0] === 'a' ? 1 : -1);
      current = qty.reduce((sum,n,i) => sum + n * catalog[i].price,0);
    }
  }
  // SAVE10 is the only supported coupon. Independent half-up oracle.
  const expected = rate ? current - Math.floor((current + 5) / 10) : current;
  return {qty, cart:Object.freeze({initial,current,rate}), expected};
}
function evaluateTrace(events, baseline, patch, controls) {
  const {cart,expected} = basket(events);
  const before = baseline(cart);
  const after = patch(basket(events).cart);
  const test = {name:'Recorded basket',cart,expected,before,after,pass:after===expected};
  const tests = [...controls.tests,test];
  const reproduced = before !== expected;
  return {...controls, index:tests.length-1, events:[...events], steps:events.map(describeEvent),
    tests,reproduced,verified:reproduced && tests.every(t => t.pass)};
}
if (typeof module !== 'undefined') module.exports = {basket,evaluateTrace};
