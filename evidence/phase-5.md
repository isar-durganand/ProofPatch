# Phase 5 · 13 December 2026 · GitHub review

## Understand and plan
The owner requested GitHub integration with human-approved pull requests, automated regression checks and Codex review. At inception the project checkout had no remote and no local GitHub CLI. Build the write operation for a GitHub-hosted runner. No remote publication or review is authorized by this local development task.

The original fixture must stay broken to reproduce PP-001. Introduce a shipping calculation in release.js, reachable through shop.html?build=release. Transfer the generated change only when its source matches. Review a diff tied to the exact commit. Reject stale or missing confirmation. Use a new branch, open a PR and request Codex review. Never merge in automation. Record observed local checks separately from future GitHub activity.

## Implementation
Commit 438db1d added the [proposal workflow](../.github/workflows/propose.yml), [PR checks](../.github/workflows/check.yml), [review collector](../.github/workflows/review-record.yml), [review guidance](../AGENTS.md) and [delivery runner](../delivery.py). The offline classifier re-derives the change from the recorded inputs. The runner checks the original source, recording and patch hashes, converts the single edit to a release diff and verifies that Git can apply it.

The preview job has read permission. Publication requires the publish checkbox and the SHA-256 of the base commit, newline and patch bytes. This ID binds the reviewed proposal to the revision. It is public and does not authenticate a person. Configure required environment reviewers for an enforced independent gate. GitHub branch rules govern merging.

## Local evidence
- [Proposed diff](release.patch) and [PR body preview](pr-preview.md) from the implementation commit. Its ID is historical. Generate a new preview after any commit.
- [Measurements](release-validation.json) cover 26 replay steps across six recordings and 56,028 arithmetic comparisons using the proposed release. Only the isolated copy was patched.
- [Local checks](phase5-tests.txt) include nine Node tests, the original browser suite, five final delivery tests, and YAML parsing and Bash syntax checks on all three workflows. The Git rehearsal stages only release.js. Negative cases cover missing confirmation, a changed base, a modified patch, duplicate proposals, stale inputs and unexpected release changes.

## Clean checkout setback
The first clean clone rejected replay.json as changed. Phase 4 had hashed CRLF bytes before Git normalized the file. The LF bytes hashed to 1fe7f2b4… and the same content with CRLF hashed to a4ce8339…, matching the historical report. Commit fa09cfb accepts either serialization and retains rejection of any other change. The line-ending regression test applies the same proposal to both encodings. A fresh preview was generated against fa09cfb.

## Local PR rehearsal
In a second clean clone based on fa09cfb, a local-only branch applied the reviewed patch as one insertion and one deletion in release.js. The [rehearsal measurements](pr-rehearsal.json) identify the temporary commit 92f54e7. It is not part of main or a hosted PR. The strict release check, five delivery tests and nine Node tests passed. Running the Phase 4 generator again in that clone passed 26 browser pairs and 56,028 arithmetic checks, confirming that the laboratory baseline still reproduced the bug.

## Codex review record
Local Codex implementation review identified that patching checkout.js directly removes the required failing baseline. The dedicated release calculation preserves this evidence. Review also separated review requests from actual review records. The collector lists submitted reviews only on the current head and does not infer approval from a comment, emoji or missing findings. This is a development note, not an independent GitHub Codex review.

## Ship and automate
See [GitHub setup and approval procedure](../GITHUB.md). No remote was configured, no GitHub environment or rule was changed, and no hosted workflow, public PR, Codex response or human approval has been observed. Later attach the actual PR URL, workflow run links, reviewer feedback, changes and final decision. Keep records for superseded commits separate. Model and reasoning settings for this session were unavailable. Used OpenAI documentation for review behavior and Playwright for browser observations.
