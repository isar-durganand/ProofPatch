# ProofPatch
A local lab for catching checkout fixes that only work on one example.

**[Day 1 plan](evidence/day-01.md) · [Engineering evidence](evidence/results.md) · [Tests](tests/checkout.test.js)**

## Try it
Download or clone the repo and open index.html in Chrome or Edge. No account, build or API key. Selectors preview immediately. Run verification repeats the checks and records a local entry. Export JSON saves the displayed results.

1. Remove the speaker. The old code deducts ₹320 from ₹2,400. It should deduct ₹240.
2. Choose Hardcode ₹2,160 and run. The reported case passes but six other cases fail.
3. Recalculate the discount and run again. Inspect the diff and expand a test to compare amounts.
4. Open Run history to replay saved settings. History is browser-local, limited to 20 runs and may reset when moving files or using private mode.

![Checkout verification](evidence/workspace.png)

## Reproduce
Run from the project root with Node 24 and Python 3.13 or 3.14.
```sh
node --test
python -m pip install playwright==1.66.0
python -m playwright install chromium
python tests/browser.py
```
The browser test uses installed Chrome on Windows when available, otherwise Playwright Chromium. It refreshes the screenshot. Node tests have no dependencies.

## Boundaries
checkout.js contains controlled snapshots, explicit expected totals and three prewritten implementations. app.js renders those results. The preview shows the executed return statements. Nothing rewrites the user's files. Browser checks exercise ProofPatch itself. No automatic bug discovery, generated fixes, external checkout recording or GitHub integration yet.

## Next experiment
Replace the snapshots with a small interactive storefront. Capture add, apply coupon and remove events. Replay the same trace on both implementations and check the visible total against an independently written expectation. Keep the shortcut as a negative control.
