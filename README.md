# ProofPatch
A local lab for catching checkout fixes that only work on one example.

**[Day 1 plan](evidence/day-01.md) · [Engineering evidence](evidence/results.md) · [Tests](tests/checkout.test.js)**

## Try it
Open [shop.html](shop.html) in a browser. The two starter items cost ₹3,200. Apply SAVE10 and remove the Pulse speaker. Click **Verify this basket** to bring the recorded actions into the workspace as an eighth check. Try the hardcoded fix and inspect the six failures. Use Run verification to save a manual run, then export JSON.

[Phase 2 evidence](evidence/phase-2.md) · [Desktop](evidence/shop.png) · [Mobile](evidence/shop-mobile.png) · [Export](evidence/trace.json)

## Original preset examples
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
The browser test uses installed Chrome on Windows when available, otherwise Playwright Chromium. It refreshes the current screenshots and timestamped trace in evidence/. Review changes before committing. Node tests have no dependencies.

## Boundaries
checkout.js contains controlled snapshots, explicit expected totals and three prewritten implementations. app.js renders those results. The preview shows the executed return statements. Nothing rewrites the user's files. Browser checks exercise ProofPatch itself. No automatic bug discovery, generated fixes, external checkout recording or GitHub integration yet.

## Next experiment
Phase 2 adds basket.js for event replay. The original seven controls remain fixed. The next experiment is automated execution of the recorded actions in two separate storefront browser contexts, with screenshots for each action.
