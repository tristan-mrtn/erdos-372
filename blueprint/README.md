# Blueprint

The blueprint presents the Lean proof statement by statement, with the Lean declarations of each statement and the dependency graph. It is published at https://tristan-mrtn.github.io/erdos-372/, with a [PDF version](https://tristan-mrtn.github.io/erdos-372/blueprint.pdf). It is built with [leanblueprint](https://github.com/PatrickMassot/leanblueprint) and follows the article [`docs/erdos-372.tex`](../docs/erdos-372.tex), which stays the reference for the mathematics.

| File | Content |
|---|---|
| [`src/content.tex`](src/content.tex) | The statements, their Lean names and their dependencies, shared by both versions |
| [`src/macros.tex`](src/macros.tex) | Theorem environments and macros, shared by both versions |
| [`src/web.tex`](src/web.tex), [`src/plastex.cfg`](src/plastex.cfg) | Web version, compiled by plasTeX |
| [`src/print.tex`](src/print.tex), [`src/latexmkrc`](src/latexmkrc) | PDF version, compiled by latexmk and pdflatex |
| [`../scripts/build_blueprint.sh`](../scripts/build_blueprint.sh) | Builds both versions into `blueprint/web/` |
| [`../scripts/blueprint_lean_links.py`](../scripts/blueprint_lean_links.py) | Writes the page that the Lean links open (see below) |
| [`../scripts/check_blueprint_names.sh`](../scripts/check_blueprint_names.sh) | Checks with Lean that every Lean name of the blueprint exists |

## Building it

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install leanblueprint                    # plasTeX and its plugins
bash scripts/build_blueprint.sh              # web version in blueprint/web, and the PDF if latexmk is installed
python3 -m http.server -d blueprint/web      # then open http://localhost:8000
```

pip installs pygraphviz from a wheel that includes graphviz, so nothing else is needed for the web version. The PDF needs a TeX distribution with latexmk; without one, the script builds only the web version. plasTeX's warning "Could not find a valid vector imager" is harmless: the blueprint has no picture.

The `leanblueprint` command itself is not used: it expects the Lean project at the root of the git repository, and here it lives in `lean/`. The script runs plasTeX and latexmk as `leanblueprint web` and `leanblueprint pdf` do.

## Checks

- `scripts/build_blueprint.sh` fails if a `\uses`, a `\proves` or (when it builds the PDF) a `\ref` names a label that does not exist, and if a name `Erdos372Project.…` is not declared in `lean/Erdos372/`.
- `scripts/check_blueprint_names.sh` runs `#check` on every Lean name of the blueprint, those of Mathlib and formal-conjectures included. It reads `blueprint/lean_decls`, which the build writes, and needs the compiled Lean project:

  ```sh
  cd lean && lake build && bash ../scripts/check_blueprint_names.sh
  ```

  It replaces leanblueprint's `checkdecls`, which would be a new Lake dependency.

The [Blueprint workflow](../.github/workflows/blueprint.yml) runs both on every pull request and every push to `main`, and attaches the built site to the run as the artifact `blueprint`. On `main`, it then publishes the site on GitHub Pages.

## Lean links

The project builds no API documentation (doc-gen4). leanblueprint links each Lean name to `<dochome>/find/#doc/<name>`, and [`src/web.tex`](src/web.tex) sets `\dochome{.}`, so the links open `blueprint/web/find/`, a page that `scripts/blueprint_lean_links.py` writes at each build. It sends the names of this project to their line in the Lean source on `main`, `Nat.maxPrimeFac` and its lemmas to the source of formal-conjectures at the pinned commit, and the other names to the Mathlib documentation, which follows the latest Mathlib rather than the pinned commit.

## Adding an entry

```latex
\begin{lemma}[Optional title]
  \label{lem:name}
  \lean{Erdos372Project.lemma_name, Erdos372Project.other_lemma}
  \leanok
  \uses{def:setA}
  Statement.
\end{lemma}

\begin{proof}
  \leanok
  \uses{lem:other, M:theta}
  Sketch of the proof.
\end{proof}
```

- `\label`: in Sections 1 and 3 to 9, the label of the statement in the article. The graph names each node by the part of its label after the last colon, so keep that part unique. Definitions are labelled by their Lean name.
- `\lean`: the full names of the Lean declarations, separated by commas.
- `\leanok` in the statement: the statement is formalized. In the proof: the proof is formalized, without `sorry`.
- `\uses` in the statement: the definitions it needs. In the proof: the statements and definitions the proof uses.
- `\mathlibok` marks a result taken from Mathlib or formal-conjectures. Give it a proof with `\leanok` too: the graph shows a statement as fully proved only when all its ancestors are.

The statements share one counter per section, as in the article, so Lemma 3.4 here is Lemma 3.4 there. A statement added in Sections 1 or 3 to 9 shifts the numbers that follow it: add one there only where the article adds it. Section 2 holds the entries that the article does not number (the results used from Mathlib and formal-conjectures, and the notation of the later sections), and may grow freely.
