# Phase 4 · 13 December 2026 · Evidence-driven repair

## Understand and plan
The request is automated AI diagnosis and patch generation in the project checkout. Phase 3 ran a predefined candidate, so the central risk is accidentally reusing its answer. Keep offline processing per AGENTS.md. Exclude candidate code, recorded patched amounts, recorded expected amounts and prior verdicts from model inputs. Take event codes, original observations and the original function. Recompute expectations with the Python receipt oracle.

Use an interpretable local learner and symbolic program synthesis for the controlled store. Require evidence of a failure, reject ambiguous explanations, then apply the emitted patch to a temporary copy and repeat identical browser actions. Keep unseen actions and boundary tests separate. Do not apply the patch to the demonstration baseline.

Codex session used the webapp-testing skill for browser verification. The desktop model selection and effort setting were not visible. The local repair model is separate from the Codex session. No external AI service, API charge or account required.

## Build
[Local model](../diagnosis.py) · [Generator and verification](../repair.py) · [Replay input](replay.json)

The seeded nearest-centroid model learns 10 formula classes from 640 synthetic examples with varying prices, percentage changes and small rounding noise. Each training example groups three observations. Classes vary the subtotal, discount basis and discount multiplier. Measurements are grouped by decreases, unchanged baskets and increases. Missing directions, a clean baseline, an unknown fault or disagreement with source blocks generation.

The observed error ratios were −0.10, 0 and +0.10. The nearest class used the old coupon basis. The same expression had to match all 15 original observations exactly. A symbolic search evaluated nine other formulas against independently recomputed expected amounts. Among zero-error results it requires a unique smallest edit. The resulting [diff](checkout.patch) changes one operand at checkout.js line 4. It converges on the same expression as the earlier manually supplied candidate.

## Setback and correction
The initial feature used residual divided by current subtotal. A synthetic mutation that reused the initial amount for both operands failed classification. Dividing by absolute basket movement when nonzero separates those effects. The unchanged group still uses the current subtotal. Retested all nine mutated programs. These are synthetic checks from the same grammar used in training and informed feature design. They do not measure general-purpose accuracy.

## Test and review
[Model and UI log](diagnosis-tests.txt) · [Browser execution](repair-run.txt) · [Interactive review](repair.html) · [JSON measurements](repair.json)

- The leakage test removes recorded answers and the candidate function before inference. The generator only reads the original expression, original amounts and event sequences. The exact-match guard and search share a constrained grammar, so the classifier is an additional check. A deterministic search alone could solve this small fixture.
- Git checked and applied the generated diff in a temporary checkout fixture. Reference and shortcut functions were replaced by throwing stubs. Browser comparisons used the original entry point in both versions. Six mismatches were observed across 26 steps. All 26 patched observations matched, including 11 steps from two held-out sequences. These cover a mixed basket with coupon removal and reapplication, and removal of the last item.
- The patched JavaScript passed 56,028 exact comparisons across four initial amounts, seven rates and 2,001 current subtotals. No AI score can override these checks.
- The offline report keeps one paired screenshot per recording at its first failure or last passing action. Its JSON carries every step and SHA-256 hashes of the report input, LF-normalized checkout source and generated patch. Hashes support comparison, not authorship proof.

## Ship and automate
The [README](../README.md) and Windows launcher cover fresh runs. The [workflow](../.github/workflows/check.yml) is configured to use fresh Phase 3 results, check the model, run the generated patch and test the report. All recorded runs are local. No remote publication, hosted CI result or third-party review claimed.

Limits include one tightly specified JavaScript function shape, fixed catalog, integer paise, three residual groups and 10 formula classes. The explanatory text comes from a report template. There is no LLM reasoning over arbitrary repositories. Future validation should use an independently authored bug family and unseen recordings.
