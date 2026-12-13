# Day 1 engineering record · 13 December 2026
[Scope and design](day-01.md) · [Working screen](workspace.png) · [Browser output](browser.txt) · [Node output](test.txt) · [Replay data](run.json)

## Build
- cb9426e established the goal, constraints and evidence rules.
- 574c4ec implemented integer arithmetic, independent expected values, a patch and two negative controls.
- 1aa5e96 added the browser workspace, JSON export, local history, Python Playwright checks and a CI definition.

## Test
The initial subtotal is ₹3,200. Removing the ₹800 speaker should reduce the 10% discount from ₹320 to ₹240. The original function returned ₹2,080. The selected fix returned ₹2,160.
| Implementation | Reported case | Suite | Verdict |
|---|---|---|---|
| Original | Fail | 3/7 | Rejected |
| Constant ₹2,160 | Pass | 1/7 | Rejected |
| Updated subtotal | Pass | 7/7 | Verified for these checks |

Five Node tests passed, including a separate rounding check over 2,001 values. Chrome exercised the desktop view, rejection of the constant, JSON download, history replay, 390px viewport and evidence navigation. See [test source](../tests/browser.py). Playwright was missing and the first package download could not resolve the registry. A workspace-local installation succeeded with network permission.

## Review
Self-review found that the constant can charge more than the subtotal on a smaller basket. Replaced the discount label with a signed adjustment. Reviewed the resulting desktop screenshot. The browser test checks overflow on mobile, not full visual accessibility. No independent PR review yet.
The diff reads the second source line of each one-line function. Multiline implementations will need a real diff. History records settings and verdicts, not immutable artifacts. Export JSON for the full case matrix.

## Document and ship
[README](../README.md) covers reproduction and demo limits. The local static release runs by opening index.html. No public deployment, remote push, competition form submission or user interviews.

## Automate
[GitHub Actions workflow](../.github/workflows/check.yml) specifies both suites on pushes, pull requests and manual dispatch. Only local execution has been observed. Attach a real workflow run after publication.

## Model discipline
Model and effort values were not visible. No model comparisons claimed. For the next task, record the actual settings in the [session log](session-template.md). Compare two available effort levels on the same isolated fixture and base commit. Record attempts, elapsed time, test outcomes and review corrections. Preserve failures too.
