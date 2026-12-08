#!/usr/bin/env bash
# Audit: re-check every project module with `leanchecker` (one module per invocation: running them
# in parallel ran out of memory on a 16 GB machine), then replay the dependency cone of the main
# theorems and run the faithfulness checks. Run from the lean/ directory:
#   bash ../scripts/audit.sh
# Takes a few minutes; needs about 4 GB of RAM at a time.
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
fail=0
for m in Reduction Mertens Character MertensMod8 Roots Sieve ChebyshevStep Blocks Density; do
  if lake env leanchecker "Erdos372.$m" >/dev/null 2>&1; then echo "leanchecker Erdos372.$m: OK"
  else echo "leanchecker Erdos372.$m: FAILED"; fail=1; fi
done
lake env lean audit/Cone.lean | grep -E '^\[(main|neg[123])\]|kernel rejected' || fail=1
lake env lean audit/Faithfulness.lean 2>&1 | grep -E '^\[(statement|control)\]|error' || fail=1
exit $fail
