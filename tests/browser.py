from pathlib import Path
import json
from playwright.sync_api import sync_playwright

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
    page.screenshot(path=str(root/'evidence/workspace.png'), full_page=True)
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
    assert page.locator('#evidence').is_visible()
    assert not errors, errors
    browser.close()
    print("PASS: desktop, rejected shortcut, export, history, mobile replay, evidence, no page errors")
