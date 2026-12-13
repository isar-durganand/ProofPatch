# Working on ProofPatch
Keep the demo offline and limited to our own fixtures. Never execute a user's source.
Use integer paise. Round the discount once, half up. Require a failing baseline, a passing identical replay and green controls before calling a fix verified.
Before committing, run node --test. For UI changes run python tests/browser.py with Playwright installed. Explain skipped checks.
Record decisions, outcomes and setbacks in evidence/ as work happens. Only record model and effort settings if visible. Never publish transcripts containing personal data, keys or local paths.
Keep user data and local environment files out of Git. Publishing and remote changes need owner authorization.

## Review guidelines
For PP-001, review the change to release.js against the original checkout and the expected receipt totals. Check removals, increases, empty baskets, no coupon and half-paisa rounding. Flag changes to the frozen baseline or expected values that hide the bug. Check that the human approved the actual proposed diff and that browser checks exercise the release function. A Codex review never substitutes for human approval. Do not merge automatically.
