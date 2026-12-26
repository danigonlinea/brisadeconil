#!/usr/bin/env bash
set -euo pipefail

repo=danigonlinea/brisadeconil

use_project_node() {
  cd "$(git rev-parse --show-toplevel)"
  local expected
  expected="v$(<.nvmrc)"
  if [[ "$(node --version 2>/dev/null || true)" != "$expected" ]]; then
    local nvm_script="${NVM_DIR:-$HOME/.nvm}/nvm.sh"
    if [[ ! -s "$nvm_script" ]]; then
      echo "Install Node $expected or make nvm available." >&2
      return 1
    fi
    # nvm can reference unset environment variables during initialization.
    set +u
    # shellcheck source=/dev/null
    source "$nvm_script"
    nvm use
    set -u
  fi
  [[ "$(node --version)" == "$expected" ]]
}

merge_verified_pr() {
  local pr="$1" verified_sha="$2" ready
  ready=$(GH_VERIFIED_SHA="$verified_sha" gh pr view "$pr" --repo "$repo" \
    --json state,isDraft,baseRefName,headRefOid,mergeStateStatus,statusCheckRollup \
    --jq '
      .state == "OPEN" and (.isDraft | not)
      and .baseRefName == "main" and .headRefOid == env.GH_VERIFIED_SHA
      and .mergeStateStatus == "CLEAN"
      and any(.statusCheckRollup[];
        .workflowName == "Quality Checks" and .name == "Checks"
        and .status == "COMPLETED" and .conclusion == "SUCCESS")
      and all(.statusCheckRollup[];
        if .__typename == "StatusContext" then .state == "SUCCESS"
        else .status == "COMPLETED"
          and (.conclusion == "SUCCESS" or .conclusion == "NEUTRAL" or .conclusion == "SKIPPED")
        end)
    ')
  if [[ "$ready" != true ]]; then
    echo "PR #$pr is not ready to merge. Check CI, merge requirements, and the verified SHA." >&2
    return 1
  fi

  gh pr merge "$pr" --repo "$repo" --merge --match-head-commit "$verified_sha" \
    --subject "chore(deps): merge npm dependency updates (#$pr)"
  gh pr view "$pr" --repo "$repo" --json state,mergeCommit,url
}

case "${1:-}" in
  update)
    use_project_node
    npm update --save --package-lock-only --ignore-scripts --strict-peer-deps --engine-strict
    ;;
  verify)
    use_project_node
    npm ci --strict-peer-deps --engine-strict
    npm audit --audit-level=moderate
    npm run typecheck:react
    npm run lint
    # validate.sh runs Astro check, the production build, and the SEO audit.
    bash scripts/validate.sh
    ;;
  merge)
    if [[ $# != 3 || ! "$2" =~ ^[0-9]+$ || ! "$3" =~ ^[0-9a-f]{40}$ ]]; then
      echo "Usage: $0 merge <PR number> <verified full SHA>" >&2
      exit 2
    fi
    merge_verified_pr "$2" "$3"
    ;;
  *)
    echo "Usage: $0 {update|verify|merge <PR number> <verified full SHA>}" >&2
    exit 2
    ;;
esac
