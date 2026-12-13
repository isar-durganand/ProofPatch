import hashlib
import json
from pathlib import Path
import sys
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from reproduce import CHROME, sync_playwright
folder = Path(sys.argv[1]) if len(sys.argv)>1 else root/'runs/repair'
record = json.loads((folder/'repair.json').read_bytes())
assert record['verdict']=='Verified'
assert record['probes']==56028
assert len(record['cases'])>=6 and sum(c['heldOut'] for c in record['cases'])==2
assert all(s['after']==s['expected'] for c in record['cases'] for s in c['steps'])
assert hashlib.sha256((root/'checkout.js').read_text().encode()).hexdigest()==record['sourceLF_SHA256']
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path=str(CHROME) if CHROME.exists() else None)
    page = browser.new_page(viewport={'width':1320,'height':1040})
    page.set_default_timeout(8000)
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto((folder/'repair.html').resolve().as_uri(),wait_until='networkidle')
    assert page.inner_text('#before')=='₹2,080'
    assert page.inner_text('#after')=='₹2,160'
    page.screenshot(path=str(folder/'repair-preview.png'),full_page=True)
    page.locator('summary').first.click()
    assert page.locator('#alternatives tr').count()==9
    for i,c in enumerate(record['cases']):
        page.select_option('#cases',index=i)
        page.wait_for_function('Array.from(document.images).every(img=>img.complete && img.naturalWidth>0)')
        assert page.locator('#actions tr').count()==len(c['steps'])
    for selector in ['#json','#patch']:
        with page.expect_download() as dl:
            page.click(selector)
        data = dl.value.path().read_bytes()
        if selector=='#json':
            assert json.loads(data)==record
        else:
            assert data==(folder/'checkout.patch').read_bytes()
            assert hashlib.sha256(data).hexdigest()==record['patchSHA256']
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors,errors
    browser.close()
print('PASS: evidence viewer, all recordings, download hashes, unchanged baseline and mobile width')
