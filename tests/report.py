"""Check the portable replay viewer and independent amount expectations."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from reproduce import CHROME, plan, sync_playwright

folder = Path(sys.argv[1]) if len(sys.argv)>1 else root/'runs/latest'
results = json.loads((folder/'replay.json').read_text(encoding='utf8'))
cases = results['cases']
assert [case['verdict'] for case in cases[:4]] == ['Verified','Verified','No failure','No failure']
assert cases[0]['steps'][-1]['original']==208000
assert cases[1]['steps'][-1]['original']==228000
assert cases[0]['steps'][-1]['shortcut']==216000
assert results['shortcutRejected'] and results['patchedAllPass']
for bad in [[],['x'],['a9'],['c'],['a1','r0'],['a2','c','c'],['a2']*101]:
    try:
        plan(bad)
    except ValueError:
        continue
    raise AssertionError(bad)

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True,executable_path=str(CHROME) if CHROME.exists() else None)
    page = browser.new_page(viewport={'width':1320,'height':1000})
    page.set_default_timeout(6000)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((folder/'replay.html').resolve().as_uri(),wait_until='networkidle')
    assert page.inner_text('#left')=='₹2,080' and page.inner_text('#right')=='₹2,160'
    assert page.locator('#download').evaluate('el=>getComputedStyle(el).color!==getComputedStyle(el).backgroundColor')
    page.screenshot(path=str(folder/'comparison.png'),full_page=True)
    for i,case in enumerate(cases):
        page.locator('#cases button').nth(i).click()
        for mode in ['shortcut','patched']:
            page.select_option('#mode',value=mode)
            assert page.inner_text('#verdict')==('Rejected' if mode=='shortcut' else case['verdict'])
            for j, step in enumerate(case['steps']):
                page.locator('#steps button').nth(j).click()
                for selector,key in [('#left','original'),('#right',mode)]:
                    assert int(page.inner_text(selector).replace('₹','').replace(',','').replace('−','-'))*100==step[key]
                page.wait_for_function('Array.from(document.images).every(img=>img.complete && img.naturalWidth>0)')
    with page.expect_download() as download:
        page.click('#download')
    assert json.loads(download.value.path().read_text(encoding='utf8'))==results
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors, errors
    browser.close()
print('PASS: all report steps, screenshots, controls, malformed events, JSON download and 390px viewport')
