#!/usr/bin/env bash
# Checks that every Lean name cited by the blueprint with \lean{...} exists: `#check` on each name
# of blueprint/lean_decls, which plasTeX writes with the web version (scripts/build_blueprint.sh).
# Run it from the lean/ directory, after `lake build`.
set -euo pipefail
decls=../blueprint/lean_decls
if [ ! -s "$decls" ]; then
  echo "FAILURE: $decls is missing; build the blueprint first." >&2
  exit 1
fi
if ! { echo "import Erdos372"; sed 's/^/#check @/' "$decls"; echo; } | lake env lean --stdin; then
  echo "FAILURE: a Lean name of the blueprint does not exist (error above)." >&2
  exit 1
fi
echo "OK: the $(wc -w < "$decls" | tr -d ' ') Lean names of the blueprint exist."
