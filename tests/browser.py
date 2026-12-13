from pathlib import Path
import json
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    chrome = Path(__import__('os').environ.get('ProgramFiles','/nonexistent')) / Path('Google/Chrome/Application/chrome.exe')
    browser = p.chromium.launch(headless=True, executable_path=str(chrome) if chrome.exists() else None)
    page = browser.new_page(viewport={"width": 1320, "height": 1020})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto((root / 'index.html').as_uri(), wait_until="networkidle")
    assert 'Verified' in page.locator('#status').inner_text()
    assert '2,080' in page.locator('#receipts').inner_text()
    page.screenshot(path=str(root/'evidence/current-workspace.png'), full_page=True)
    page.select_option('#fix', index=1)
    page.click('#run')
    assert 'Rejected' in page.locator('#status').inner_text()
    assert '1 / 7' in page.locator('#score').inner_text()
    with page.expect_download() as dl:
        page.click('#save')
    result = json.loads(dl.value.path().read_text())
    assert not result['verified'] and result['tests'][0]['pass']
    page.click('a[href="#history"]')
    page.click('#entries button')
    page.set_viewport_size({"width":390,"height":844})
    page.select_option('#scenario', index=1)
    page.select_option('#fix', index=0)
    assert '720' in page.locator('#receipts').inner_text()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.click('a[href="#evidence"]')
    expect(page.locator('#evidence')).to_be_visible()
    page.set_default_timeout(6000)
    page.set_viewport_size({"width":1320,"height":960})
    page.click('a[href="shop.html"]')
    page.wait_for_load_state("networkidle")
    assert page.locator('#original').inner_text() == '₹3,200'
    page.fill('#code','oops')
    page.click('#apply')
    assert 'Unknown' in page.inner_text('#message')
    page.fill('#code','save10')
    page.click('#apply')
    assert page.inner_text('#original') == '₹2,880'
    page.click('[aria-label="Remove Pulse speaker"]')
    assert page.inner_text('#original') == '₹2,080'
    assert page.inner_text('#patched') == '₹2,160'
    page.screenshot(path=str(root/'evidence/shop.png'), full_page=True)
    page.click('#verify')
    page.wait_for_selector('#status')
    assert '8 / 8' in page.inner_text('#score')
    assert 'Remove Pulse speaker' in page.inner_text('#story')
    with page.expect_download() as dl:
        page.click('#save')
    trace = json.loads(dl.value.path().read_text())
    assert trace['verified'] and trace['events']==['a0','a1','c','r1']
    assert trace['tests'][-1]['expected']==216000
    dl.value.save_as(str(root/'evidence/trace.json'))
    page.select_option('#fix', index=1)
    assert 'Rejected' in page.inner_text('#status')
    page.click('#run')
    page.goto((root/'index.html').as_uri()+'#history')
    page.locator('#entries button').first.click()
    expect(page.locator('#workspace')).to_be_visible()
    assert 'Remove Pulse speaker' in page.inner_text('#story')
    assert 'Rejected' in page.inner_text('#status')
    page.set_viewport_size({"width":390,"height":844})
    page.click('a[href="shop.html"]')
    page.wait_for_selector('#apply')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.click('#clear')
    page.click('#apply')
    assert 'Add an item' in page.inner_text('#message')
    page.click('[aria-label="Add Loop earbuds"]')
    page.click('#apply')
    page.click('[aria-label="Increase Loop earbuds"]')
    assert page.inner_text('#patched')=='₹2,160'
    assert page.inner_text('#original')=='₹2,280'
    page.screenshot(path=str(root/'evidence/shop-mobile.png'),full_page=True)
    page.click('[aria-label="Decrease Loop earbuds"]')
    page.click('#undo')
    assert page.inner_text('#original')=='₹2,280'
    page.click('#apply')
    assert page.inner_text('#original')=='₹2,400'
    page.click('#reset')
    page.click('#verify')
    page.wait_for_selector('#status')
    assert 'No failure' in page.inner_text('#status')
    assert not errors, errors
    print("PASS: invalid coupon, stale discount, cart replay, exported trace, shortcut rejection, restored history, mobile controls, no failure guard")
    browser.close()
    print("PASS: desktop, rejected shortcut, export, history, mobile replay, evidence, no page errors")
