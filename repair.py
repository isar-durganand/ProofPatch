"""Fit a local model, synthesize a patch and verify the actual diff in an isolated copy."""
import argparse
import hashlib
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import reproduce
from diagnosis import Example, infer

ROOT = Path(__file__).resolve().parent
HELD = [('New mixed basket',['a2','a1','c','d1','a0','x','c','r2']),
        ('Last item removed',['a0','c','r0'])]
sha = lambda data: hashlib.sha256(data).hexdigest()


def read_cases(data):
    if data.get('unit')!='paise' or not 4<=len(data['cases'])<=5:
        raise ValueError('Use a Phase 3 replay with the four control sequences.')
    cases, rows = [], []
    for i,case in enumerate(data['cases']):
        codes = [step['code'] for step in case['steps']]
        if i<4 and codes!=reproduce.DEFAULTS[i][1]:
            raise ValueError('Missing or altered control sequence.')
        name = reproduce.DEFAULTS[i][0] if i<4 else 'Imported recording'
        steps = reproduce.plan(codes)
        initial = 0
        for step,raw in zip(steps,case['steps']):
            if step['code']=='c':
                initial = step['subtotal']
            if step['code']=='x':
                initial = 0
            value = raw['original']
            if type(value)!=int or abs(value)>100000000:
                raise ValueError('Invalid observed amount.')
            rows.append(Example(initial,step['subtotal'],10 if step['coupon'] else 0,value,step['expected']))
            step.update(recorded=value,initial=initial)
        cases.append((name,steps))
    return cases,rows


def verify_copy(folder, source, diff, cases):
    # Copy only the local fixture. Disable the existing reference implementation.
    for name in ['shop.html','shop.css','style.css','shop.js','basket.js','release.js',
                 'product0.svg','product1.svg','product2.svg']:
        shutil.copyfile(ROOT/name,folder/name)
    isolated = source[:source.index('function candidate(')] + (
        "function candidate() { throw Error('Reference disabled'); }\n"
        "function shortcut() { throw Error('Shortcut disabled'); }\n"
        "if(typeof module !== 'undefined') module.exports = original;\n")
    js = folder/'checkout.js'
    js.write_bytes(isolated.encode())
    (folder/'checkout.patch').write_bytes(diff.encode())
    for args in [['--check'],[]]:
        subprocess.run(['git','apply',*args,'checkout.patch'],cwd=folder,check=True)
    # The browser still calls original(), now patched on disk.
    store = folder/'shop.js'
    store.write_text(store.read_text(encoding='utf8').replace('Browser replay · ${mode}',
                     'Generated patch · isolated copy'),encoding='utf8')
    probe = subprocess.run(['node',str(ROOT/'tests/repair-probes.cjs'),str(js)],cwd=folder,
                           check=True,capture_output=True,text=True)
    count = int(probe.stdout)
    evidence = []
    with reproduce.sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True,executable_path=str(reproduce.CHROME) if reproduce.CHROME.exists() else None)
        try:
            for name,steps in cases:
                original = reproduce.capture(browser,'original',steps)
                for s in steps:
                    s['before'] = s.pop('original')
                with patch.object(reproduce,'ROOT',folder):
                    changed = reproduce.capture(browser,'original',steps)
                first = None
                for i,s in enumerate(steps):
                    s['after'] = s.pop('original')
                    if s.get('recorded',s['before'])!=s['before']:
                        raise ValueError('Current baseline diverges from the recording.')
                    if s['after']!=s['expected']:
                        raise ValueError(f'Generated patch failed {name} at step {i+1}.')
                    if first is None and s['before']!=s['expected']:
                        first = i
                index = first if first is not None else len(steps)-1
                evidence.append(dict(name=name,steps=steps,frame=index,
                    beforeImage=original[index],afterImage=changed[index],
                    heldOut='recorded' not in steps[0]))
            version = browser.version
        finally:
            browser.close()
    return evidence, count, version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report',type=Path,default=ROOT/'evidence/replay.json')
    parser.add_argument('--out',type=Path,default=ROOT/'runs/repair')
    args = parser.parse_args()
    raw = args.report.read_bytes()
    cases,rows = read_cases(json.loads(raw))
    source = (ROOT/'checkout.js').read_text(encoding='utf8')
    result = infer(rows,source)
    print('Generated:',result['replacement'],flush=True)
    cases.extend((name,reproduce.plan(codes)) for name,codes in HELD)
    with TemporaryDirectory(prefix='proofpatch-') as temp:
        evidence, count, browser = verify_copy(Path(temp),source,result['patch'],cases)
    frames = [[c.pop('beforeImage'),c.pop('afterImage')] for c in evidence]
    result.update(cases=evidence,probes=count,browser=browser,time=datetime.now(timezone.utc).isoformat(),
                  reportSHA256=sha(raw),sourceLF_SHA256=sha(source.encode()),
                  patchSHA256=sha(result['patch'].encode()),unit='paise',verdict='Verified')
    data = json.dumps(result,indent=2)
    template = (ROOT/'repair-template.html').read_text(encoding='utf8')
    html = template.replace('/*REPAIR*/',data).replace('/*SHOTS*/',json.dumps(frames))
    args.out.mkdir(parents=True,exist_ok=True)
    for filename,text in [('repair.json',data),('checkout.patch',result['patch']),('repair.html',html)]:
        (args.out/filename).write_bytes(text.encode())
    print('PASS:',sum(len(c['steps']) for c in evidence),'browser pairs,',count,'JS arithmetic checks')


if __name__=='__main__':
    main()
