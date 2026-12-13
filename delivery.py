"""Preview and validate one PP-001 release change. No network calls."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch

import reproduce
from repair import HELD, read_cases
from diagnosis import infer

ROOT = Path(__file__).resolve().parent


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def expected_release(source, edit):
    # Limit edits to the exact original function. Never execute imported diffs.
    original = source.split('function candidate(')[0].split('\n',1)[1]
    before = ('// The shipping checkout is independent of the frozen laboratory baseline.\n'
              'const releaseCheckout = (() => {\n' + original +
              'return original;\n})();\nif (typeof module !== \'undefined\') module.exports = releaseCheckout;\n')
    old = 'return '+edit['original']+';'
    require(before.count(old)==1, 'Ambiguous edit location')
    after = before.replace(old,'return '+edit['replacement']+';')
    return before,after


def proposal(record, source, raw, diff, current):
    require(record['verdict']=='Verified' and record['sourceLF_SHA256']==digest(source.encode()),
            'Unverified or stale repair')
    # The original Phase 4 snapshot was hashed on Windows before Git normalized it.
    lf = raw.replace(b'\r\n',b'\n')
    require(record['reportSHA256'] in {digest(lf),digest(lf.replace(b'\n',b'\r\n'))},
            'Recording changed')
    require(record['patchSHA256']==digest(diff) and diff==record['patch'].encode(), 'Patch changed')
    _,rows = read_cases(json.loads(raw))
    edit = infer(rows,source)
    require(edit['patch']==record['patch'], 'Fresh synthesis disagrees')
    before,after = expected_release(source,edit)
    require(current in (before,after), 'Release has unexpected changes')
    delta = ''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
                                        'a/release.js','b/release.js'))
    return before,after,delta


def review_id(base, delta):
    return digest((base+'\n'+delta).encode())


def authorize(approval, base, delta, current, before):
    require(current==before, 'Repair already present')
    require(approval==review_id(base,delta), 'Missing or stale approval')


def validate(folder, before, after, delta):
    for name in ['shop.html','shop.css','style.css','shop.js','basket.js','checkout.js',
                 'product0.svg','product1.svg','product2.svg']:
        shutil.copyfile(ROOT/name,folder/name)
    target = folder/'release.js'
    target.write_bytes(before.encode())
    subprocess.run(['git','apply','-'],cwd=folder,input=delta.encode(),check=True)
    require(target.read_text(encoding='utf8')==after,'Diff does not reproduce proposed file')
    probes = subprocess.check_output(['node',str(ROOT/'tests/repair-probes.cjs'),str(target)],cwd=folder,text=True)
    observations = []
    with reproduce.sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True,executable_path=str(reproduce.CHROME) if reproduce.CHROME.exists() else None)
        try:
            for name,codes in reproduce.DEFAULTS+HELD:
                steps = reproduce.plan(codes)
                reproduce.capture(browser,'original',steps)
                with patch.object(reproduce,'ROOT',folder):
                    reproduce.capture(browser,'release',steps)
                require(all(s['release']==s['expected'] for s in steps), 'Release mismatch in '+name)
                observations.append(dict(name=name,steps=steps))
        finally:
            browser.close()
    require(any(s['original']!=s['expected'] for c in observations for s in c['steps']), 'Passing baseline')
    return int(probes),observations


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--approve',help='Materialize only the exact approved local diff')
    cli.add_argument('--require-fixed',action='store_true')
    args = cli.parse_args()
    base = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    ev = ROOT/'evidence'
    target = ROOT/'release.js'
    current = target.read_text(encoding='utf8')
    before,after,delta = proposal(json.loads((ev/'repair.json').read_bytes()),
        (ROOT/'checkout.js').read_text(encoding='utf8'),(ev/'replay.json').read_bytes(),
        (ev/'checkout.patch').read_bytes(),current)
    if args.require_fixed:
        require(current==after, 'The PR must contain the exact verified release repair')
    if args.approve is not None:
        authorize(args.approve,base,delta,current,before)
    with TemporaryDirectory(prefix='pp-release-') as temp:
        count,cases = validate(Path(temp),before,after,delta)
    out = ROOT/'runs/delivery'
    out.mkdir(parents=True,exist_ok=True)
    key = review_id(base,delta)
    state = 'already fixed' if current==after else 'proposed'
    body = (f'## PP-001 · Recalculate SAVE10 after changes\n\n'
            f'Base commit `{base}`  \nReview ID `{key}`\n\n'
            'Only release.js changes. The speaker case rises from ₹2,080 to ₹2,160. '
            'The extra earbuds case falls from ₹2,280 to ₹2,160.\n\n'
            f'Passed {sum(len(c["steps"]) for c in cases)} release browser steps and {count:,} arithmetic checks.\n\n'
            'Review the actual diff and checks before merging. The original laboratory fixture stays unchanged.\n')
    (out/'body.md').write_text(body,encoding='utf8')
    (out/'release.patch').write_bytes(delta.encode())
    (out/'validation.json').write_text(json.dumps(dict(base=base,state=state,reviewId=key,
        probes=count,cases=cases,unit='paise'),indent=2),encoding='utf8')
    print(state,base,key)
    print(delta)
    if args.approve is not None:
        require(target.read_text(encoding='utf8')==before,'Release changed during tests')
        target.write_bytes(after.encode())


if __name__=='__main__':
    main()
