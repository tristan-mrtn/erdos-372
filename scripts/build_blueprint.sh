#!/usr/bin/env bash
# Builds the blueprint: the web version in blueprint/web, then the PDF, copied to
# blueprint/web/blueprint.pdf, if latexmk is installed. Needs `pip install leanblueprint`.
# Fails if a \uses, \proves or \ref names a label that does not exist. Run it from any directory.
set -euo pipefail
cd "$(dirname "$0")/../blueprint/src"
log=$(mktemp)
plastex -c plastex.cfg web.tex 2>&1 | tee "$log"
if grep -q "could not be resolved" "$log"; then
  echo "FAILURE: a \\uses or \\proves names a label that does not exist (error above)." >&2
  exit 1
fi
# plasTeX writes < and > in formulas as {\lt} and {\gt}, which MathJax spaces as letters, not as
# relations: drop the braces.
perl -pi -e 's/\{\\([lg]t)\}/\\$1 /g' ../web/*.html
python3 ../../scripts/blueprint_lean_links.py
if command -v latexmk > /dev/null; then
  latexmk -interaction=nonstopmode -halt-on-error -output-directory=../print
  if grep -q "There were undefined references" ../print/print.log; then
    echo "FAILURE: a \\ref, \\uses or \\proves names a label that does not exist (see blueprint/print/print.log)." >&2
    exit 1
  fi
  cp ../print/print.pdf ../web/blueprint.pdf
else
  echo "latexmk is not installed: no PDF."
fi
