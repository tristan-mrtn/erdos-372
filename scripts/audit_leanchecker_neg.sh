#!/usr/bin/env bash
# Audit, negative control for `leanchecker`: compile audit/LeanCheckerControl.lean (which smuggles
# a false theorem past the elaborator) into a scratch .olean and check that leanchecker rejects it.
# Run from the lean/ directory:  bash ../scripts/audit_leanchecker_neg.sh
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
lake env lean -o "$tmp/AuditBad.olean" audit/LeanCheckerControl.lean; echo "lean (compile) exit=$? (expected 0: lean accepts the file)"
LEAN_PATH="$tmp:$(lake env printenv LEAN_PATH)" lake env leanchecker AuditBad; rc=$?
echo "leanchecker AuditBad exit=$rc (expected non-zero)"
[ $rc != 0 ]
