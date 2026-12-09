"""Writes blueprint/web/find/index.html, the page that the Lean links of the blueprint open.

leanblueprint links each Lean name to <dochome>/find/#doc/<name>, a page of the API documentation
(doc-gen4), which this project does not build. web.tex sets \\dochome{.}, so the links open this
page instead. It sends each name of blueprint/lean_decls (written by plasTeX) to its line in
lean/Erdos372 on GitHub, the names of formal-conjectures to its source and the other names to the
Mathlib documentation. It fails if a name of the project is not declared in lean/Erdos372, which
catches a typo without Lean. Run it after plasTeX, from any directory.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "https://github.com/tristan-mrtn/erdos-372/blob/main/"
FORMAL_CONJECTURES = ("https://github.com/google-deepmind/formal-conjectures/blob/"
                      "599cfdfc8758de33186b134b3da34563305b7e9c/"
                      "FormalConjecturesForMathlib/Data/Nat/MaxPrimeFac.lean")
MATHLIB = "https://leanprover-community.github.io/mathlib4_docs/find/#doc/"
DECLARATION = re.compile(r"(?:noncomputable )?(?:theorem|lemma|def) (\S+)")

project = {}
for path in sorted((ROOT / "lean" / "Erdos372").glob("*.lean")):
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if m := DECLARATION.match(line):
            # Every declaration of lean/Erdos372 is in the namespace Erdos372Project.
            project[f"Erdos372Project.{m[1]}"] = f"{SOURCE}{path.relative_to(ROOT)}#L{number}"

links = {}
for name in (ROOT / "blueprint" / "lean_decls").read_text(encoding="utf-8").split():
    if name.startswith("Erdos372Project."):
        if name not in project:
            sys.exit(f"FAILURE: {name} is not declared in lean/Erdos372.")
        links[name] = project[name]
    elif "maxPrimeFac" in name:
        # Mathlib has its own Nat.maxPrimeFac now; the statement uses the one of formal-conjectures.
        links[name] = FORMAL_CONJECTURES
    else:
        links[name] = MATHLIB + name

page = ROOT / "blueprint" / "web" / "find" / "index.html"
page.parent.mkdir(parents=True, exist_ok=True)
page.write_text(f"""<!DOCTYPE html>
<meta charset="utf-8">
<title>Lean declaration</title>
<script>
const links = {json.dumps(links, indent=1)};
location.replace(links[decodeURIComponent(location.hash.replace(/^#doc\\//, ""))] ?? "../");
</script>
""", encoding="utf-8")
print(f"OK: {page.relative_to(ROOT)} links {len(links)} Lean names.")
