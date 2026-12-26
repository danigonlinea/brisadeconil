---
name: update-dependencies
description: Update Brisa de Conil's npm dependencies to the latest compatible versions, verify the site, open a PR, and merge after CI passes. Use when asked to actualizar dependencias, renovar paquetes npm, or run the dependency update workflow.
---

# Update npm dependencies

Run this workflow on request. A request to run the full workflow authorizes the PR and merge. A request limited to inspection, local changes, or opening a PR ends at that step.

1. Read the root [AGENTS.md](../../../AGENTS.md). Fetch `origin/main` and start a fresh branch `chore/update-dependencies-<date>` from it. Use a separate worktree if needed to preserve existing changes. If resuming this workflow, reuse its branch and PR after confirming their contents. Check for overlapping open npm update PRs before publishing.
2. From the update checkout run `bash <skill-dir>/scripts/update-dependencies.sh update`. Resolve `<skill-dir>` to the absolute path of this skill when using a separate worktree. Load the project's Node version before running npm commands directly.
3. Run `npm ci --ignore-scripts --strict-peer-deps --engine-strict` so `npm outdated` compares the installed lockfile versions with wanted and latest, including dev dependencies. Exit code 1 with outdated packages is expected. Review stable latest versions outside the current ranges, checking release notes, Node engines, and peer dependencies. Update related packages together when compatible. Use `npm pkg set` to change their existing ranges and regenerate the lockfile with the helper's `update` command. Defer incompatible versions or updates that require code migrations and report the reason.
4. Run `npm audit --package-lock-only --audit-level=moderate`. For confirmed audit findings, try `npm audit fix --package-lock-only --ignore-scripts --strict-peer-deps --engine-strict --audit-level=moderate`. Review the diff in `package.json` and `package-lock.json`. Keep the dependency-only scope and resolve conflicts without peer dependency bypasses or force flags. If there are no dependency changes, close the workflow with the audit result and any deferred updates.
5. Run `bash <skill-dir>/scripts/update-dependencies.sh verify`. Smoke-test the site with `npm run dev` and inspect the homepage and any affected pages in the browser as described in `AGENTS.md`. Fix regressions or drop the failing update, then rerun the gates. Continue to publication only after verification passes.
6. Commit only the changed dependency files with an English `chore(deps): …` message and record the full commit SHA. Push the branch, then open a PR against `main` with `gh pr create`. Include the version changes, deferred updates, and verification results. On retry, check for the existing PR before creating one.
7. Wait for GitHub Actions' `Quality Checks / Checks` to appear and finish. Use `gh pr checks <PR> --watch --fail-fast` after the checks register. If CI passes and the user requested the full workflow, run `bash <skill-dir>/scripts/update-dependencies.sh merge <PR> <verified-full-SHA>`. The helper checks the PR and its CI again before merging. Confirm GitHub reports `MERGED`. For a failed check, investigate the logs and repeat verification for any new commit. If CI or a GitHub merge requirement remains blocked, leave the PR open and report the blocker.

Report the PR link, final state, and any packages deferred. After merging, include the merge commit shown by GitHub.
