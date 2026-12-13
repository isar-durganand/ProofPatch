"""Run only the bundled storefront. No web server or external account required."""
import argparse
import base64
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
CHROME = Path(__import__('os').environ.get('ProgramFiles','/nonexistent')) / Path('Google/Chrome/Application/chrome.exe')
PRODUCTS = ['Orbit headphones', 'Pulse speaker', 'Loop earbuds']
PRICES = [240000, 80000, 120000]
DEFAULTS = [
    ('Speaker removal', ['a0','a1','c','r1']),
    ('Extra earbuds', ['a2','c','a2']),
    ('Unchanged basket', ['a0','a1','c']),
    ('Coupon removed', ['a0','c','x','a1','d0']),
]


def plan(events):
    """Independent receipt oracle. Do not consult JS or imported expectations."""
    if not isinstance(events, list) or not 1 <= len(events) <= 100:
        raise ValueError('Select a recording with 1 to 100 actions.')
    qty, coupon, steps = [0,0,0], False, []
    for code in events:
        if code == 'c' and not coupon and sum(qty):
            coupon, label = True, 'Apply SAVE10'
        elif code == 'x' and coupon:
            coupon, label = False, 'Remove SAVE10'
        elif isinstance(code, str) and re.fullmatch('[adr][012]', code):
            action, i = code[0], int(code[1])
            if action != 'a' and not qty[i]:
                raise ValueError('Cannot remove a missing item.')
            label = {'a':'Add ', 'd':'Decrease ', 'r':'Remove '}[action] + PRODUCTS[i]
            qty[i] = 0 if action == 'r' else qty[i] + (1 if action == 'a' else -1)
        else:
            raise ValueError('Invalid shopping action or coupon order.')
        subtotal = sum(q*p for q,p in zip(qty, PRICES))
        expected = subtotal - ((subtotal+5)//10 if coupon else 0)
        steps.append(dict(code=code, label=label, subtotal=subtotal, expected=expected,
                          count=sum(qty), coupon=coupon))
    return steps


def amount(locator):
    raw = locator.inner_text().replace(',', '').replace('−', '-')
    if not re.fullmatch(r'-?₹[0-9]+', raw):
        raise ValueError('Unexpected checkout display: ' + raw)
    return int(raw.replace('₹','')) * 100


def capture(browser, mode, steps):
    context = browser.new_context(viewport={'width':1280,'height':1000}, locale='en-IN')
    errors = []
    try:
        page = context.new_page()
        page.set_default_timeout(8000)
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto((ROOT/'shop.html').as_uri()+'?build='+mode, wait_until='networkidle')
        page.locator('#clear').click()
        frames = []
        for number, step in enumerate(steps,1):
            code = step['code']
            if code == 'c':
                page.fill('#code','SAVE10')
                page.click('#apply')
            elif code == 'x':
                page.click('#apply')
            else:
                page.get_by_role('button',name=step['label'],exact=True).click()
            if (page.locator('#timeline li').count() != number
                    or page.inner_text('#count') != f"({step['count']})"
                    or page.locator('#code').is_editable() == step['coupon']
                    or amount(page.locator('#subtotal')) != step['subtotal']
                    or page.inner_text('#message') or errors):
                raise RuntimeError(f"{mode} diverged at step {number}: {step['label']} {errors}")
            step[mode] = amount(page.locator('#observed'))
            page.mouse.move(1,1)
            image = page.locator('#cart').screenshot(animations='disabled')
            frames.append(base64.b64encode(image).decode('ascii'))
        return frames
    finally:
        context.close()


def run(browser, cases, version):
    results, images = [], []
    for name, events in cases:
        steps = plan(events)
        images.append({mode:capture(browser,mode,steps)
                       for mode in ('original','patched','shortcut')})
        results.append(dict(name=name, steps=steps))
    green = all(s['patched']==s['expected'] for case in results for s in case['steps'])
    rejected = any(s['shortcut']!=s['expected'] for case in results for s in case['steps'])
    for case in results:
        failures = [i for i,s in enumerate(case['steps']) if s['original']!=s['expected']]
        case['firstFailure'] = failures[0]+1 if failures else None
        case['verdict'] = ('Rejected' if not green or not rejected else
                           'Verified' if failures else 'No failure')
        print(case['name'],case['verdict'], 'first mismatch',case['firstFailure'])
    report = dict(time=datetime.now(timezone.utc).isoformat(),browser=version,
                  unit='paise',cases=results,patchedAllPass=green,shortcutRejected=rejected)
    return report, images


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--trace',type=Path,help='Phase 2 storefront export to include')
    cli.add_argument('--out',type=Path,default=ROOT/'runs/latest')
    args = cli.parse_args()
    cases = list(DEFAULTS)
    if args.trace:
        try:
            events = json.loads(args.trace.read_text(encoding='utf-8-sig'))['events']
            plan(events)
        except (OSError,KeyError,TypeError,ValueError) as exc:
            cli.error(f'Cannot replay this export: {exc}')
        cases.append(('Your recording', events))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=str(CHROME) if CHROME.exists() else None)
        try:
            report, images = run(browser, cases, browser.version)
        finally:
            browser.close()
    args.out.mkdir(parents=True,exist_ok=True)
    data = json.dumps(report,indent=2)
    html = (ROOT/'report-template.html').read_text(encoding='utf8')
    html = html.replace('/*RESULTS*/',data).replace('/*FRAMES*/',json.dumps(images))
    (args.out/'replay.json').write_text(data,encoding='utf8')
    (args.out/'replay.html').write_text(html,encoding='utf8')
    print('Browser',report['browser'], 'screenshots',sum(len(c['steps'])*3 for c in report['cases']))
    if ([c['firstFailure'] for c in report['cases'][:4]] != [4,3,None,None]
            or not report['patchedAllPass'] or not report['shortcutRejected']):
        raise SystemExit('Unexpected replay results. Inspect replay.html.')


if __name__ == '__main__':
    main()
