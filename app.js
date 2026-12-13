const $ = id => document.getElementById(id);
const money = n => (n<0?'−':'')+'₹' + (Math.abs(n)/100).toLocaleString('en-IN', {minimumFractionDigits:n%100 ? 2 : 0});
let trace;
function validTrace(events) {
  try { basket(events); return true; } catch { return false; }
}
function selectTrace(events) {
  trace = events;
  if (!$('scenario').options[3]) $('scenario').add(new Option('Recorded basket'));
  $('scenario').selectedIndex=3;
}
const raw = new URLSearchParams(location.search).get('trace');
if(raw !== null) {
  const events = raw ? raw.split('.') : [];
  if(validTrace(events)) selectTrace(events);
  else $('workspace').prepend('Invalid recording. Showing the default example instead.');
}
let report, runs = [];
try {
  const saved = JSON.parse(localStorage.getItem('proofpatch-v1'));
  if(Array.isArray(saved)) runs = saved.filter(r => r && ([0,1,2].includes(r.index) || (r.index===3 && validTrace(r.events))) && [0,1,2].includes(r.fix) && Number.isFinite(r.time)).slice(0,20);
} catch {}
function replay(manual) {
  const index = $('scenario').selectedIndex, fix = $('fix').selectedIndex;
  const patch = [candidate,shortcut,original][fix];
  const controls = verify(index===3?0:index,patch);
  const result = index===3 ? evaluateTrace(trace,original,patch,controls) : controls;
  const {tests,verified,removed,added} = result;
  const t = tests[result.index], passed = tests.filter(x => x.pass).length;
  report = {...result, time:new Date().toISOString(), unit:'paise', fixture:'PP-001', fix:$('fix').value};
  $('story').textContent = 'Apply 10% off a ₹3,200 basket, then ' + t.name.toLowerCase() + '.';
  if(result.steps) $('story').textContent = result.steps.join(' → ') || 'Empty basket';
  $('status').textContent = !result.reproduced ? 'No failure' : verified ? '✓ Verified' : '× Rejected';
  $('status').className = verified ? 'good' : 'bad';
  $('score').textContent = passed + ' / ' + tests.length + ' passed';
  $('receipts').innerHTML = [t.before,t.after].map((total,i) => {
    const ok = total === t.expected;
    return '<div class="receipt"><div class="line"><strong>'+ (i?'After patch':'Before patch')+'</strong><b class="'+(ok?'good':'bad')+'">'+(ok?'Pass':'Fail')+'</b></div>'+
    '<div class="line">Subtotal<span>'+money(t.cart.current)+'</span></div><div class="line">Adjustment<span>'+(total>t.cart.current?'+':'−')+money(Math.abs(t.cart.current-total))+'</span></div>'+
    '<div class="total">Total<strong class="'+(ok?'green':'red')+'">'+money(total)+'</strong></div></div>';
  }).join('');
  $('note').textContent = 'Expected '+money(t.expected)+'  ·  '+(verified?'The coupon now uses the updated subtotal.':t.pass?'This case passes, but other baskets fail.':'The patched total still misses the target.');
  if(!result.reproduced){
    $('status').className='note';
    $('note').textContent='The original total matches the expected amount. Apply SAVE10 before changing the basket to reproduce the bug.';
  }
  $('tests').innerHTML = tests.map(x => '<details><summary><span class="'+(x.pass?'green':'red')+'">'+(x.pass?'✓':'×')+'</span>'+x.name+'</summary><small>Expected '+money(x.expected)+' · Got '+money(x.after)+'</small></details>').join('');
  $('diff').replaceChildren();
  for(const [sign,line] of removed===added ? [[' ',removed]] : [['−',removed],['+',added]]) {
    const row = document.createElement('div');
    row.textContent = sign+'   '+line;
    row.className = sign==='+'?'green':sign==='−'?'red':'';
    $('diff').append(row);
  }
  if(manual) {
    runs.unshift({index,fix,time:Date.now(),verified,events:result.events,reproduced:result.reproduced});
    runs.length = Math.min(runs.length,20);
    try {localStorage.setItem('proofpatch-v1',JSON.stringify(runs))} catch { $('entries').previousElementSibling.textContent='Storage unavailable. Runs last until reload.' }
    $('status').textContent += ' · '+new Date().toLocaleTimeString();
  }
}
function route(){
  const view = ['history','evidence'].includes(location.hash.slice(1)) ? location.hash.slice(1) : 'workspace';
  document.querySelectorAll('section').forEach(el => el.hidden = el.id!==view);
  document.querySelectorAll('nav a').forEach(a => a.classList.toggle('active',a.hash==='#'+view));
  $('entries').textContent = runs.length?'':'No manual runs yet. Run verification in the workspace to save one.';
  for(const r of runs){
    const button = document.createElement('button');
    button.textContent = new Date(r.time).toLocaleString()+' · '+(r.index===3?'Recorded basket':cases[r.index][0])+' · '+$('fix').options[r.fix].value+' · '+(r.reproduced===false?'No failure':r.verified?'Verified':'Rejected');
    button.onclick = () => {
      if(r.index===3) selectTrace(r.events);
      else $('scenario').selectedIndex=r.index;
      $('fix').selectedIndex=r.fix;
      replay(false);
      location.hash='workspace';
    };
    $('entries').append(button);
  }
}
$('run').onclick = () => replay(true);
$('scenario').onchange = $('fix').onchange = () => replay(false);
$('save').onclick = () => {
  const a = document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:'application/json'}));
  a.download='proofpatch-'+Date.now()+'.json';
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
window.onhashchange=route;
replay(false);
route();
