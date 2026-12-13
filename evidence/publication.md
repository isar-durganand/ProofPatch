# Codex Evidence Pack · Public release

[Repository](https://github.com/isar-durganand/ProofPatch) · [Actions](https://github.com/isar-durganand/ProofPatch/actions/workflows/check.yml)

## 13 December 2026
### [PR #1 · Recalculate SAVE10 after basket changes](https://github.com/isar-durganand/ProofPatch/pull/1)

**Merged on 13 December 2026.** The owner separately authorized the merge after the PR review. The branch and PR jobs were green at recheck, and GitHub confirmed the expected head `c1082c6`. [Merge commit b622bb7](https://github.com/isar-durganand/ProofPatch/commit/b622bb780a9247b6afe257cc6bfcb1af25406fb5) landed on main. The [post-merge run](https://github.com/isar-durganand/ProofPatch/actions/runs/49137095122) passed. The pre-merge snapshot below is retained unchanged.

The owner approved opening PP-001 and requesting Codex review after the preview. The base and SHA-256 review ID still matched. Git pushed [c1082c6](https://github.com/isar-durganand/ProofPatch/commit/c1082c6e681e0987b042c06884da955dee0938d7) and the PR was opened through GitHub's web interface. The preview workflow did not publish it. The [one-line diff](https://github.com/isar-durganand/ProofPatch/pull/1/files) matched the reviewed hunk exactly. Only release.js changed.

| Evidence | Result |
|---|---|
| [Branch run](https://github.com/isar-durganand/ProofPatch/actions/runs/49136189638) and [PR run](https://github.com/isar-durganand/ProofPatch/actions/runs/49136301561) | Both passed. The PR job checked the release formula and the one-file scope. |
| [Manual Codex request](https://github.com/isar-durganand/ProofPatch/pull/1#issuecomment-7676253393) | Asked about quantity changes, removals, empty baskets, rounding and preserving the lab fixture. |
| [Connector summary](https://github.com/isar-durganand/ProofPatch/pull/1#issuecomment-7676256312) and [review receipt](https://github.com/isar-durganand/ProofPatch/pull/1#issuecomment-7676274558) | Completed on c1082c6 with no findings. No follow-up edit was needed. |
| [Evidence collection](https://github.com/isar-durganand/ProofPatch/actions/runs/49136626196) | Passed. The collector reads submitted reviews. The connector replied in the conversation, so the review links above supplement that artifact. |

The PR was open and unmerged at capture. Approval to open the PR was separate from a formal GitHub approval, of which there were none. [Machine-readable snapshot](pp-001.json) includes the exact head, review result, job steps and artifact digests.

### Hosted verification

| Check | Observed result |
|---|---|
| [Public source](https://github.com/isar-durganand/ProofPatch/tree/b0e0c45259bae483abb232d638594b23fc6347a4) | The corrected base for PP-001 |
| [Verify replay #2](https://github.com/isar-durganand/ProofPatch/actions/runs/49132460941) | Success, including the browser suite, diagnosis, patch replay and release validation |
| [Checkout replay artifact](https://github.com/isar-durganand/ProofPatch/actions/runs/49132460941/artifacts/16683109113) | 1,974,161 bytes. Subject to GitHub artifact retention |
| [Review checkout repair #1](https://github.com/isar-durganand/ProofPatch/actions/runs/49132700904) | Preview passed. Publication was skipped by design |

The local preview and the hosted summary agreed on review ID `e4b8266ddc5bb9f667e775e7f9b215ae98523d89596d46134b2e37f5a9381e5d`. [Inspect the proposal](release.patch). Only release.js changes. SAVE10 uses the current subtotal. The proposed totals are ₹2,160 for both the speaker removal and extra earbuds examples. The unchanged lab reproduces ₹2,080 and ₹2,280 respectively. Validation passed 26 browser steps and 56,028 integer arithmetic checks.

This publication log lives on the evidence branch to keep the reviewed base unchanged. Preview approval, PR creation, a submitted GitHub review and a merge are distinct milestones.

### Codex CLI static review

The first local review could not access its sandbox. A second attempt received an incomplete multiline diff and was discarded. The final request supplied the full staged release.js diff, resulting file, cart model, storefront wiring, probes and delivery runner as plain text. The reviewer was instructed to use only those materials. It found no actionable issue with the one-line change and confirmed that the browser validation code targets the release function. It did not run tests. See the [complete final response](codex-static-review.txt).

This is a Codex CLI review of the proposed diff, separate from a GitHub connector review. At the time of preview, the code review settings required a GitHub connection. No human sign-off or hosted PR review is inferred from the CLI output.

### First run and correction
The [first Linux Actions run](https://github.com/isar-durganand/ProofPatch/actions/runs/49132208106/job/151137703612) passed the Node tests and failed at the evidence tab. The test read visibility immediately after the hash change. The fix waits for the visible view using a retrying Playwright assertion and keeps the original condition. The same guard covers return navigation from history.

The owner authorized public release, Actions and a first human-approved PR for the reviewed PP-001 release change. The local rehearsal is documented in [Phase 5](phase-5.md). It is not a hosted review. The public copy uses GitHub's no-reply address for author and committer privacy. All 14 development commits retain their messages, timestamps and parent order. Local paths and browser build details were removed, two environment-specific previews were omitted and the evidence checksum was refreshed. Commit IDs therefore differ from earlier local logs. Historical review IDs are not reusable.

| Original local ID | Public commit |
|---|---|
| cb9426e | [3e72f61](https://github.com/isar-durganand/ProofPatch/commit/3e72f61a3080a926ec618c1dc453b5db6606cdbd) |
| 574c4ec | [37ba5da](https://github.com/isar-durganand/ProofPatch/commit/37ba5daffba7dbded8398101e8674f7f652526d3) |
| 1aa5e96 | [1dadc32](https://github.com/isar-durganand/ProofPatch/commit/1dadc3249f51f639f348eb841798c4c2cd8f2fe8) |
| aa284ed | [6f6d01e](https://github.com/isar-durganand/ProofPatch/commit/6f6d01eb568941d46fdfd5d5c0c49119e13583ab) |
| bcf5529 | [bcf8282](https://github.com/isar-durganand/ProofPatch/commit/bcf8282b961d7a1ccafbd65f41b3f8dba1433247) |
| 498967c | [325bd1a](https://github.com/isar-durganand/ProofPatch/commit/325bd1a323c23bcb483b574cdc648550b31d6b97) |
| 823e440 | [601bd6a](https://github.com/isar-durganand/ProofPatch/commit/601bd6ada17e9acd2b7fa833c1086a1df5233d9d) |
| a534c2b | [c7efc61](https://github.com/isar-durganand/ProofPatch/commit/c7efc613ed73f841d86441f34990dd418ece9dc3) |
| 2bbe612 | [378e490](https://github.com/isar-durganand/ProofPatch/commit/378e49063df4f6b04673bf3535b92d8089e9b8ae) |
| 7d4d790 | [3aef75f](https://github.com/isar-durganand/ProofPatch/commit/3aef75f55c4c41568ee380b0736c7621f3e730d3) |
| 23d7815 | [6e4a294](https://github.com/isar-durganand/ProofPatch/commit/6e4a2940283445a34e3a89d3aa1f214c3429d499) |
| 438db1d | [81942d1](https://github.com/isar-durganand/ProofPatch/commit/81942d163c7fa61bec913d276b73162ab2fa8280) |
| fa09cfb | [2b2d4dc](https://github.com/isar-durganand/ProofPatch/commit/2b2d4dcd51042616b77c7742e460e3a3266b269c) |
| 06a5c03 | [fbd02c3](https://github.com/isar-durganand/ProofPatch/commit/fbd02c3b810d301ef515d7bfd26cdd8afca4a49b) |
