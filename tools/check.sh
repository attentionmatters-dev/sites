#!/usr/bin/env bash
# Runs the same checks locally and in CI.
#
# Usage: tools/check.sh [revision-range]
# Needs hugo (tools/install_hugo.sh) and uv on the PATH. The checks of the website
# first, then the shared quality gate (tools/gate.sh), which covers the given
# range, by default origin/main..HEAD. Secret scanning (gitleaks), CodeQL and the
# image smoke test run in CI only.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== Build sites (Hugo)"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
for dir in sites/*/; do
  site=$(basename "$dir")
  hugo --source "$dir" --minify --quiet --panicOnWarning --destination "$out/$site"
done

echo "== Site rules (links, no external resources, nginx hosts)"
python3 tools/check_sites.py "$out"

echo "== Glossary links (first use of each term)"
python3 tools/link_glossary.py --check

echo "== Editorial inventory (sources, fixed dates and addresses, length, review)"
python3 tools/check_editorial.py

echo "== English pages (informational; binding for ready pull requests in CI)"
python3 tools/translate.py --check || true

echo "== Architecture pictures (drawn from the current models)"
uv run --locked python tools/pictures.py --check

echo "== Tool tests"
uv run --locked pytest -q --cov --cov-report=xml

echo "== Red flags (changed content; terms from SITES_RED_FLAGS or .redflags)"
python3 tools/check_red_flags.py || true

echo "== Hugo pin (Dockerfile)"
python3 tools/check_dockerfile_hugo.py

tools/gate.sh "$@"
