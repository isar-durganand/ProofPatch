# Phase 3 · 13 December 2026

## Understand and plan
Request: automate browser reproduction in the project checkout and preserve evidence. Phase 2 calculated two totals in one page. Here each build gets a clean Playwright browser context. Drive the local storefront with clicks, inspect rendered amounts, and capture the basket at each step. No user accounts or external sites.

Acceptance criteria
- Observe an undercharge and an overcharge in the original checkout. Confirm the candidate against independently calculated totals after every action.
- Include a passing baseline and an intentionally hardcoded fix. Neither can earn a verified verdict.
- Use only the event list from a custom Phase 2 export. Reject impossible sequences. Disregard verdicts and totals in the imported report.
- Deliver a portable HTML comparison, JSON measurements and reproducible commands. Keep the checked-in report separate from subsequent runs.

Codex used the webapp-testing skill for native Python Playwright checks. No model/effort selector or usage data was visible. No comparative model claim.

## Build
[Runner](../reproduce.py) · [Store](../shop.js) · [Viewer](../report-template.html) · [Automated checks](../tests/report.py)

The runner opens three clean browser contexts per scenario in a single headless browser. Each page displays one checkout implementation. The runner clears starter items and clicks real controls. After every action it compares visible item count, subtotal, coupon state and activity length with its independent plan. It reads the checkout amount from rendered text, records integer paise and captures the basket element. The reference uses separately specified prices and half-up integer arithmetic. The current catalog uses whole rupees only.

## Observations
[Interactive replay](replay.html) · [JSON](replay.json) · [Test log](phase3-tests.txt) · [Import log](phase3-import.txt)

| Scenario | First divergence | Original final | Expected and patched |
|---|---|---:|---:|
| Remove speaker | 4 · remove | ₹2,080 | ₹2,160 |
| Add earbuds again | 3 · add | ₹2,280 | ₹2,160 |
| Keep coupon and basket unchanged | None | ₹2,880 | ₹2,880 |
| Remove coupon before editing | None | ₹800 | ₹800 |

The default run contains 15 steps across four scenarios and 45 basket screenshots. All 15 candidate observations matched. The hardcoded ₹2,160 result happened to match both final bug examples but failed the preceding steps. A passing baseline earns no verification credit. A separate run imported the Phase 2 event sequence as a fifth scenario, adding four steps per implementation for 57 screenshots in total. This repeat tests import fidelity and does not count as a novel case.

## Review and test
The first screenshot showed white text on the white download button. Set an explicit foreground color and added a computed-style guard. The viewer test checks every action for both comparisons, image loading, JSON download equivalence, seven malformed sequences and overflow at 390px. The visual comparison is for human inspection. Automated verdicts use amounts and state, not pixel similarity. Nine Node tests and the existing storefront checks also ran locally.

## Ship and automate
Open replay.html offline or run replay.cmd from the Windows checkout. The [README](../README.md) covers a fresh clone and CLI import. The [workflow](../.github/workflows/check.yml) runs the default replay and viewer tests, then uploads the HTML and JSON on success. No hosted CI result, public release or PR review is claimed.

The builds share storefront code and run in distinct contexts of one browser engine. The test exercises only the controlled local fixture. Real commerce sites, automatic patch generation and cross-browser coverage are outside this phase.
