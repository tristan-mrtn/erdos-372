#!/usr/bin/env bash
# Replays every declaration of the project, and of the formal-conjectures lemmas it uses, in the
# Lean kernel with `leanchecker`. `lake build` and `#print axioms` do not catch a declaration added
# to the environment without the kernel check (for instance with `debug.skipKernelTC`); this does.
# One module at a time: each run loads all of Mathlib, and parallel runs exhaust the memory.
# The root module `Erdos372.lean` only imports the others. Run it from the lean/ directory.
set -euo pipefail
for module in $(ls Erdos372/*.lean | sed 's/\.lean$//; s|/|.|g') \
    FormalConjecturesForMathlib.Data.Nat.MaxPrimeFac; do
  lake env leanchecker "$module"
  echo "OK: $module"
done
echo "OK: every declaration replayed in the kernel."
