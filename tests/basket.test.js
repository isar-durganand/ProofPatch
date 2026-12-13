const {test} = require('node:test');
const assert = require('node:assert/strict');
const {basket,evaluateTrace} = require('../basket');
const {original,candidate,shortcut,verify} = require('../checkout');
const run = (steps,fix=candidate) => evaluateTrace(steps,original,fix,verify(0,fix));
const trace = ['a0','a1','c','r1'];
test('shopping events reproduce the ₹80 gap and isolate a shortcut',()=>{
  const result = run(trace);
  assert.equal(result.tests.at(-1).before,208000);
  assert.equal(result.tests.at(-1).after,216000);
  assert.ok(result.verified);
  assert.ok(!run(trace,shortcut).verified);
  assert.ok(!run(trace,original).verified);
});
test('same final items but different coupon timing changes the verdict',()=>{
  for(const events of [[],['a0'],['a0','c'],[...trace,'x'],[...trace,'x','c'],[...trace,'a1']]){
    assert.ok(!run(events).verified);
    assert.ok(!run(events).reproduced);
  }
});
test('empty, increase, decrease and remove entire product line',()=>{
  assert.equal(basket([...trace,'d0']).expected,0);
  assert.equal(basket([...trace,'a2','a2','d2']).expected,324000);
  assert.deepEqual(basket([...trace,'a2','a2','r2']).qty,[1,0,0]);
  assert.equal(run(['a1','c','a1']).tests.at(-1).after,144000);
});
test('invalid or out of order traces are rejected',()=>{
  for (const events of [['c'],['a3'],['d1'],['r0'],['x'],['a1','c','c'],Array(101).fill('a1')])
    assert.throws(()=>basket(events));
});
