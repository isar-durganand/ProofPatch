# GitHub review guide

## Local preview
From a Git checkout with Git, Node, Python and Playwright installed, run the following.

```sh
python tests/delivery_test.py
python delivery.py
git apply --check runs/delivery/release.patch
```

Inspect runs/delivery/body.md, validation.json and release.patch. The preview uses the current HEAD and local files. Prefer a clean checkout. It does not contact GitHub. For optional YAML and shell syntax checks, install PyYAML and Bash and run python tests/workflow_check.py.

## One-time repository setup
1. Use a GitHub repository whose main branch contains this project and its history. The [GitHub-hosted CLI](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-github-cli) runs inside Actions. Local gh is optional.
2. Enable Actions and allow workflows to create pull requests in [repository Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository). Organization policies can restrict this. The project does not approve its own PR.
3. Configure the environment **proofpatch-review** with required human reviewers if available. Require independent approval and prevent self-review where appropriate. Without those settings the checkbox and review ID provide deliberate confirmation only. See [GitHub environment reviews](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments).
4. Protect main with required PR reviews and the **verify** status check after it first appears. Dismiss stale approvals after new commits. These settings are administered on GitHub, outside the repository.
5. Connect this repository to Codex and enable code review. See [OpenAI's GitHub guide](https://developers.openai.com/codex/integrations/github/). Automatic reviews are optional.

## Review a proposal
1. Under Actions, run **Review checkout repair** on main with the checkbox off and the ID empty. Read the summary and download reviewed-release. Compare the one-line release.js edit, regression report and exact commit.
2. To decline, stop here. To approve, run the same workflow again on main, paste the 64-character review ID and select the publication checkbox. Use only the freshly generated ID. Any base change invalidates prior approval.
3. If the environment requires approval, review the pending deployment. Once approved, the workflow rechecks main and the diff, pushes a new branch and opens a PR. It requests `@codex review` in a comment. It never merges or force pushes.
4. Inspect the PR. GitHub may require a writer to approve [workflow runs on automation-created PRs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow). Wait for **verify** and a real Codex response. If the connector ignores a bot comment, request the review from a human GitHub account on the PR. Resolve findings, then obtain human review. A review ID, a bot comment and a green check each serve different purposes.
5. Run **Collect PR evidence** with the numeric PR ID. Download github-evidence.json. It lists check runs and submitted reviews tied to the current head commit. A comment-only response may need a separate permalink. Check the actual review, approval and merge decision on GitHub before adding them to the competition evidence.

## Recovery
If main advances, preview again. If the branch already exists, inspect it and any existing PR before retrying. A failed comment after PR creation leaves the PR open. A failed creation after push can leave a branch. Inspect the one-file diff and open a PR manually only with explicit approval. After the patch lands, preview reports that the release is already fixed and refuses repeat publication. The original lab remains reproducible.
