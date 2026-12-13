# Phase 2 · 13 December 2026 · Interactive storefront

## Understand and plan
The builder asked for a working e-commerce demo and continued documentation. The Day 1 presets hid how a cart arrived at its total. Success means that a reviewer can produce the ₹80 error through shopping actions and inspect that exact action sequence in a downloaded verification report.

Keep local execution and integer paise. Record successful mutations only. Derive the original subtotal at coupon application. Replay the same events for both implementations. An unchanged basket must say “No failure”, even if every check passes. No purchases or personal data. Model selector and reasoning effort unavailable in this session. No invented settings.

## Design review
Keep the existing Segoe UI and blue #315beb controls. Use ink #152238, white #ffffff, slate #536479 and mint #def7ed. Replace another table of fixtures with illustrated audio products and a live receipt. The coupon and comparison sit next to the basket so that changing a quantity shows its effect immediately.

    Store navigation                 Reset
    Illustrated audio catalog   |    Basket and coupon
    Recorded events             |    Totals and verification

Use a single column on phones. Provide explicit controls for keyboard users. A compact URL parameter carries only known shopping events across local pages without relying on shared file storage.

## Build and review
- bcf5529 added the event model and four tests. Event order matters. Applying SAVE10 after removing the speaker produces the same products with no stale discount.
- 498967c added the illustrated store, recorded basket, history and browser coverage. Original SVG artwork is local. The frontend-design skill guided the layout. Python Playwright exercised the UI following the webapp-testing skill.
- Review found a misleading verdict for an unchanged cart. The workspace now distinguishes an unreproduced failure from a rejected fix. The recorded check has its own test index after the seven controls. The browser test confirms that even a shortcut that passes this basket fails the controls.
- Preserved the original Day 1 screenshot. [Current workspace](current-workspace.png) shows the added Store link.

## Reproduction and results
1. Open [the audio store](../shop.html). The starter basket includes one headphone set and one speaker. Apply SAVE10, then remove the speaker.
2. Verify the basket. Inspect the [browser export](trace.json). Its events a0, a1, c, r1 mean add headphones, add speaker, apply coupon, remove speaker. The reducer independently reconstructs each implementation's input. The expected amount uses integer division for the 10% discount. The original and candidate share the cart reducer, so an error in the reducer itself could affect both. Explicit expected values in tests provide a separate check.
3. Change to the hardcoded fix. The recorded example passes, but only two of eight checks pass overall. Run verification and reopen the recorded basket from history.

| Browser observation | Original | Patched | What changed |
|---|---:|---:|---|
| [Desktop](shop.png) | ₹2,080 | ₹2,160 | Removed the speaker after applying SAVE10 |
| [Mobile viewport](shop-mobile.png) | ₹2,280 | ₹2,160 | Started with one set of earbuds, applied SAVE10 and doubled the quantity |

[Nine passing Node tests and two browser summaries](phase2-tests.txt) · [Event tests](../tests/basket.test.js) · [Browser script](../tests/browser.py)

## Ship and automate
Local static release with no payment or account integration. Run the commands in the [README](../README.md). The existing GitHub workflow calls both updated suites. No hosted run or public deployment claimed. Reviewed the desktop and 390px screenshots. A viewport simulation does not establish physical device support.

The starter items are seeded actions. Clear starts a new empty recording, reset restores the starter items and undo removes the last mutation. Each recording is limited to 100 events. History stores the last 20 manual runs locally. Returning through the Store navigation starts a fresh basket. A custom recording can be reopened from the verification URL or manual history. The old implementation can display a negative total on an empty discounted basket. This is intentionally visible for diagnosis. No transaction occurs.

Next, isolate before and after browser runs and capture per-step screenshots. This release replays the event sequence in JavaScript and exercises the storefront with a scripted browser test. It does not generate patches or control external stores.
