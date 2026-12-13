const get = id => document.getElementById(id);
const price = n => (n < 0 ? '−' : '') + '₹' + (Math.abs(n)/100).toLocaleString('en-IN');
const start = ['a0','a1'];
const mode = new URLSearchParams(location.search).get('build');
const build = new Map([['original',original],['patched',candidate],['shortcut',shortcut],['release',releaseCheckout]]).get(mode);
if (build) {
  document.querySelector('.guide').textContent = 'Browser replay · ' + mode;
  get('verify').hidden = true;
}
let actions = [...start];
get('products').innerHTML = catalog.map((item,i) => `
  <article><img src="product${i}.svg" alt=""><div class="info"><strong>${item.name}</strong>
  <small>${item.color}</small><div class="line"><strong>${price(item.price)}</strong>
  <button data-event="a${i}" aria-label="Add ${item.name}">+ Add</button></div></div></article>`).join('');
function render() {
  const {qty,cart,expected} = basket(actions);
  const total = (build || original)(cart);
  const patched = build ? null : candidate(cart);
  const count = qty.reduce((a,b)=>a+b,0);
  get('count').textContent = '(' + count + ')';
  get('items').innerHTML = qty.map((n,i) => {
    const {name,price:unit} = catalog[i];
    return n ? `<div class="item"><img src="product${i}.svg" alt=""><div><strong>${name}</strong>
      <div class="controls"><button data-event="d${i}" aria-label="Decrease ${name}">−</button> ${n}
      <button data-event="a${i}" aria-label="Increase ${name}">+</button>
      <button class="remove" data-event="r${i}" aria-label="Remove ${name}">Remove</button></div></div>
      <strong>${price(unit*n)}</strong></div>` : '';
  }).join('') || '<p>Your basket is empty. Add a product to start.</p>';
  get('clear').disabled = !count && !cart.rate;
  get('undo').disabled = !actions.length;
  get('apply').textContent = cart.rate ? 'Remove coupon' : 'Apply';
  get('code').readOnly = !!cart.rate;
  get('summary').innerHTML = build ? `
    <div class="line">Subtotal<strong id="subtotal">${price(cart.current)}</strong></div>
    <div class="line">Discount<strong>${price(total-cart.current)}</strong></div>
    <div class="line">Checkout total<strong id="observed" style="font-size:24px">${price(total)}</strong></div>
    <small>Browser replay · ${mode}</small>` : `<div class="line">Subtotal<strong>${price(cart.current)}</strong></div>
    <div class="line">Original discount<strong>${price(total-cart.current)}</strong></div>
    <div class="line">Original total<strong id="original">${price(total)}</strong></div>
    <div class="line">Patched total<strong id="patched">${price(patched)}</strong></div>
    <p class="${total===expected?'note':'bad'}">${total!==expected ? price(Math.abs(total-expected))+' '+(total<expected?'under':'over')+' the expected total of '+price(expected)+'.' : cart.rate?'Totals match. Change the basket to test the coupon.':'Apply SAVE10 for 10% off.'}</p>`;
  get('timeline').innerHTML = actions.map((action,i) =>
    '<li>'+describeEvent(action)+'<span>'+price((build || original)(basket(actions.slice(0,i+1)).cart))+'</span></li>').join('');
  get('timeline').scrollTop = get('timeline').scrollHeight;
  get('emptyLog').textContent = actions.length ? 'Amounts show the original total after each step.' : 'No activity yet.';
  if (build) get('emptyLog').textContent = 'Recorded checkout totals';
}
function update(next) {
  try { basket(next); } catch(error) { get('message').textContent=error.message; return; }
  actions = next;
  get('message').textContent='';
  get('code').value='SAVE10';
  render();
}
document.addEventListener('click',e=>{
  const code = e.target.dataset.event;
  if (!code) return;
  const label = e.target.getAttribute('aria-label');
  update([...actions,code]);
  (document.querySelector('[aria-label="'+label+'"]') || get('undo')).focus({preventScroll:true});
});
get('coupon').onsubmit=e=>{
  e.preventDefault();
  const {cart} = basket(actions);
  if (!cart.rate && get('code').value.trim().toUpperCase() !== 'SAVE10') {
    get('message').textContent='Unknown coupon. Try SAVE10.';
    return;
  }
  if (!cart.rate && !cart.current) {
    get('message').textContent='Add an item before applying a coupon.';
    return;
  }
  update([...actions,cart.rate?'x':'c']);
};
get('reset').onclick=()=>update([...start]);
get('clear').onclick=()=>update([]);
get('undo').onclick=()=>update(actions.slice(0,-1));
get('verify').onclick=()=>location.assign('index.html?trace='+actions.join('.')+'#workspace');
render();
