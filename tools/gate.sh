#!/usr/bin/env bash
# Runs the shared quality gate (github.com/attentionmatters-dev/quality-gate) in
# the version that the CI workflow of this project pins. In CI the action has
# already loaded it; locally this script loads that commit once into the cache.
#
# Usage: tools/gate.sh [revision-range]
set -euo pipefail
# Set by git in hooks; they would point the commands below at this project.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_PREFIX
cd "$(dirname "$0")/.."

if [ -z "${QUALITY_GATE:-}" ]; then
  pin='s|^.*uses: attentionmatters-dev/quality-gate@([0-9a-f]{40}).*$|\1|p'
  commit="$(sed -nE "$pin" .github/workflows/ci.yml | sort -u)"
  if ! [[ "$commit" =~ ^[0-9a-f]{40}$ ]]; then
    echo "Expected exactly one pinned commit of quality-gate in .github/workflows/ci.yml" >&2
    exit 1
  fi
  QUALITY_GATE="${XDG_CACHE_HOME:-$HOME/.cache}/quality-gate/$commit"
  if [ ! -d "$QUALITY_GATE" ]; then
    mkdir -p "$(dirname "$QUALITY_GATE")"
    work="$(mktemp -d "$(dirname "$QUALITY_GATE")/load.XXXXXX")"
    trap 'rm -rf "$work"' EXIT
    git -C "$work" init --quiet
    git -C "$work" fetch --quiet --depth 1 \
      https://github.com/attentionmatters-dev/quality-gate "$commit"
    git -C "$work" checkout --quiet FETCH_HEAD
    if [ ! -d "$QUALITY_GATE" ]; then # unless another run was faster
      mv "$work" "$QUALITY_GATE"
    fi
    rm -rf "$work"
    trap - EXIT
  fi
fi

exec "$QUALITY_GATE/gate.sh" "$@"
