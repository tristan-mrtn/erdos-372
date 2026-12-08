#!/usr/bin/env bash
# Audit, negative controls for scripts/check_axioms.sh. Run from the lean/ directory:
#   bash ../scripts/audit_check_axioms_neg.sh
# Builds throw-away copies of lean/ (symlinks to the built project, different `Verify.lean`)
# and checks that check_axioms.sh exits non-zero on: sorry, a custom axiom, native_decide,
# a missing theorem name. It also documents the known gap: a bad theorem that is NOT listed in
# Verify.lean is not seen. Nothing in the repository is modified.
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
here=$(pwd); script="$here/../scripts/check_axioms.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
run() { # name, expected exit (0 or 1), lean body appended to the Verify.lean header
  local name=$1 want=$2 body=$3
  local d="$tmp/$name"; mkdir -p "$d"
  for f in lakefile.toml lake-manifest.json lean-toolchain .lake Erdos372 Erdos372.lean; do ln -s "$here/$f" "$d/$f"; done
  printf 'import Erdos372\n%s\n' "$body" > "$d/Verify.lean"
  (cd "$d" && bash "$script" >"$d/out.txt" 2>&1); local rc=$?
  local ok=FAIL; { [ "$want" = 0 ] && [ $rc = 0 ]; } || { [ "$want" = 1 ] && [ $rc != 0 ]; } && ok=PASS
  echo "$ok  $name: exit=$rc (expected $([ "$want" = 0 ] && echo 0 || echo non-zero)); last line: $(grep -v '^$' "$d/out.txt" | tail -1 | cut -c1-110)"
}
run clean_control 0 '#print axioms Erdos372Project.erdos_372'
run uses_sorry 1 'theorem t : (1:Nat) = 2 := sorry
#print axioms t'
run custom_axiom 1 'axiom bad : (1:Nat) = 2
theorem t : (1:Nat) = 2 := bad
#print axioms t'
run native_decide 1 'theorem t : 2 ^ 20 = 1048576 := by native_decide
#print axioms t'
run missing_name 1 '#print axioms Erdos372Project.does_not_exist'
run unlisted_bad_theorem_GAP 0 'axiom bad : (1:Nat) = 2
theorem t : (1:Nat) = 2 := bad
#print axioms Erdos372Project.erdos_372'
