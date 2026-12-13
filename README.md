# ProofPatch

[![Verify replay](https://github.com/isar-durganand/ProofPatch/actions/workflows/check.yml/badge.svg)](https://github.com/isar-durganand/ProofPatch/actions/workflows/check.yml)

ProofPatch reproduces a stale checkout discount, generates a one-line repair and checks it in independent browser sessions. It runs offline on a controlled audio store. A human decides whether to publish a pull request.

**[Codex Evidence Pack](evidence/publication.md)** · [Day 1](evidence/day-01.md) · [Store](evidence/phase-2.md) · [Replay](evidence/phase-3.md) · [Repair](evidence/phase-4.md) · [GitHub](evidence/phase-5.md)

Download the source and open **index.html** to explore the lab. For a quick demonstration open **evidence/repair.html** locally and select a recording. These reports work without a server or API key.

![ProofPatch browser comparison](evidence/shop.png)

## Phase 5 · Human-approved GitHub pull requests

[Review instructions](GITHUB.md) · [Local evidence](evidence/phase-5.md) · [Proposed release diff](evidence/release.patch) · [Store release mode](shop.html?build=release)

In a Git checkout with the Phase 3 dependencies, run `python delivery.py` to preview the proposed repair in runs/delivery. The original lab stays reproducible. Publication requires a separate GitHub workflow dispatch. The project never automatically approves or merges a PR.

## Phase 4 · Offline AI repair

Open the [repair report](evidence/repair.html), inspect the alternatives and switch between recordings. Download the proposed diff or the measurements. The demo baseline stays buggy on purpose.

On this Windows checkout, double-click repair.cmd. On a fresh clone install Git, Node 24, Python and Playwright using the setup below. Run from the project root.

```sh
python tests/diagnosis_test.py
python repair.py
python tests/repair_view.py
git apply --check runs/repair/checkout.patch
```

The default input is evidence/replay.json. To use fresh or imported browser work, first run Phase 3, then use `python repair.py --report runs/latest/replay.json` or point it to the imported replay.json. Use --out for a new results folder. Only use results from a completed successful run. A failure may leave an older report in the same folder.

The local classifier and expression search support the supplied checkout formula family only. No hosted model, external project ingestion or automatic repository edit. Review [the method and its limitations](evidence/phase-4.md).

## Phase 3 · Automated browser reproduction

Open the [offline comparison](evidence/replay.html) for an immediate demo. Choose a recorded action, then switch from the patched checkout to the hardcoded fix. The last speaker total looks right in both runs. The other actions reveal the shortcut.

On this Windows checkout, double-click replay.cmd to generate a fresh comparison and open it locally. Python and Chrome are required. For a new clone install Playwright as documented under Reproduce below. From the project root run

```sh
python reproduce.py
python tests/report.py
python reproduce.py --trace evidence/trace.json --out runs/imported
python tests/report.py runs/imported
```



Outputs go to runs/latest unless --out is specified. Each run replaces the HTML and JSON in its output directory. Check the exit status before using a report. To import your own basket, use Store → Verify this basket → Export JSON and pass that file to --trace. Only store exports with 1–100 events are accepted. Preset-only reports have no events. Keep both the trace and the report for future comparisons.

[Engineering notes](evidence/phase-3.md) · [Measurements](evidence/replay.json) · [Tests](evidence/phase3-tests.txt)

## Checkout lab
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
Phase 3 adds independent browser contexts and per-step evidence. A future experiment could compare proposed code changes against this fixed baseline.
