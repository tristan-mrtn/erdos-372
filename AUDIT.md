# Independent audit of the Lean formalization of Erdős problem #372

## Verdict

At commit `d8db927`, the Lean kernel has checked a proof of exactly the statement of
`Erdos372.erdos_372` from formal-conjectures: it depends only on `propext`, `Classical.choice`
and `Quot.sound`, with no `sorry`, no `native_decide`, no custom axiom and no unsafe/partial
constant in its dependency cone. All 48,263 constants of that cone were re-checked by the kernel
from an empty environment. I found no escape hatch, no metaprogramming and no Unicode trick in
the project sources. I found no defect that affects the correctness of the theorem; four minor
findings are listed at the end.

## Scope

- Repository `github.com/tristan-mrtn/erdos-372`, branch `main`, commit
  `d8db927b5143215b8071233041e144bb796bb6ea` (`git ls-remote`/`git fetch` confirmed that it is
  the tip of `origin/main`; the clone had no tracked modification).
- Date: 8 December 2026.
- Auditor: Claude Sonnet 5.5 (`claude-sonnet-5-5`), run as a separate Claude Code agent. It had
  no access to the conversations that produced the proof, nor to the development working
  directories.
- What this independence covers: a different model, with no shared context, designed and ran the
  checks below, and wrote the control experiments. What it does not cover: it is the same vendor
  (Anthropic) as the models that proposed (Fable 5.2) and formalized (Opus 5.5) the proof, so
  correlated blind spots are possible; and the audit is not a human review. The mathematics of
  the article was not reviewed, because the question is whether Lean checked a faithful
  statement, not whether the article is good.
- Machine: macOS arm64, 16 GB RAM, Lean `v4.33.1`.

Files written for the audit (all in this repository):

| File | Role |
|---|---|
| `lean/audit/Cone.lean` | dependency cone, axioms, flags, kernel replay of the cone, negative controls |
| `lean/audit/Faithfulness.lean` | statement equality, `maxPrimeFac` semantics, mutated-statement controls |
| `lean/audit/LeanCheckerControl.lean` | deliberately broken module, control for `leanchecker` |
| `scripts/audit.sh` | runs `leanchecker` per module, then `Cone.lean` and `Faithfulness.lean` |
| `scripts/audit_check_axioms_neg.sh` | negative controls for `scripts/check_axioms.sh` |
| `scripts/audit_leanchecker_neg.sh` | runs `LeanCheckerControl.lean` through `leanchecker` |

`audit/Cone.lean` and `audit/LeanCheckerControl.lean` contain deliberately broken code (stated in
their headers); the `sorry` warning from `Cone.lean` is intended.

## (a) Provenance

Toolchain `leanprover/lean4:v4.33.1`; `lean --version` reports commit `819816b2e0a3...`, and
`git ls-remote https://github.com/leanprover/lean4 refs/tags/v4.33.1` returns the same commit.
Every package in `lean/.lake/packages` has the revision of `lean/lake-manifest.json`, a clean
working tree, and the official origin URL. `git ls-remote <origin>` shows each revision as a
tag or branch tip of the official repository:

| Package | Revision | Official ref |
|---|---|---|
| formal_conjectures (google-deepmind) | `599cfdfc8758` | `refs/heads/main` and `HEAD` (still the tip on 8 Dec 2026) |
| mathlib (leanprover-community) | `0df444a360ea` | `refs/tags/v4.33.1` |
| batteries, aesop, Qq, plausible, importGraph, LeanSearchClient | pinned | `refs/tags/v4.33.0` |
| Cli (leanprover/lean4-cli) | `6130a47896ce` | `refs/tags/v4.33.0` |
| proofwidgets | `4be2e3d5087e` | `refs/tags/v0.0.108` |

formal-conjectures' own `lean-toolchain` is `v4.33.1` and its manifest pins the same Mathlib
revision. `lakefile.toml` has a single `[[require]]` (formal-conjectures at the full SHA), no
`moreLeanArgs`, no `leanOptions`, no script. Not checked: the integrity of the elan toolchain
binaries beyond the version/commit string, and the origin of the cached Mathlib `.olean` files
(see (d): this does not matter for the soundness of the cone).

## (b) Build and warnings

I copied the existing project build aside, deleted `lean/.lake/build`, and rebuilt the project
(`Mathlib` and `formal_conjectures` come from their existing builds):

```
$ lake build --no-cache
...
✔ [8998/8999] Built Erdos372 (12s)
Build completed successfully (8999 jobs).
real 1:57   (log: no line other than ✔ lines; zero "warning")
```

The nine rebuilt `.olean` files and `Erdos372.olean` are byte-identical (`cmp`) to those of the
previous build. The CI run for this commit (GitHub check-runs) is `success` for both jobs, and
its log has no `warning:` line from Lean and ends with `OK: standard axioms only.`

## (c) Axioms

```
$ bash ../scripts/check_axioms.sh | tail -3
'Erdos372Project.erdos_372' depends on axioms: [propext, Classical.choice, Quot.sound]
'Erdos372Project.erdos_372_official' depends on axioms: [propext, Classical.choice, Quot.sound]
OK: standard axioms only.
```

Independently, `audit/Cone.lean` computes the transitive cone of both theorems itself (types,
values, constructors, recursor rules) rather than trusting `#print axioms`:

```
[main] cone size = 48263
[main] by top-level module: #[(Aesop, 1), (Batteries, 192), (Erdos372, 195), (FormalConjecturesForMathlib, 19), (Init, 7234), (Mathlib, 40620), (Std, 2)]
[main] axioms     : #[propext, Classical.choice, Quot.sound]
[main] opaque     : 37 total, 35 are `irreducible_def` wrappers; others: [Lean.opaqueId, String.Internal.append]
[main] unsafe/partial: []
[main] mentions sorryAx: false
[main] Lean's collectAxioms: #[propext, Classical.choice, Quot.sound]
```

The cone does not contain `Erdos372.erdos_372` (the `sorry` statement of formal-conjectures):
only its type is used, through `type_of%`.

## (d) Integrity of the environment: kernel replay

Two independent re-checks, because an `.olean` can contain declarations that never went through
the kernel (`debug.skipKernelTC`, `addDecl` tricks, a modified cache).

1. `leanchecker`, one project module per invocation (all nine, then the umbrella module, would
   not fit in parallel):

```
leanchecker Erdos372.Reduction exit=0 (24s)     leanchecker Erdos372.Roots exit=0 (18s)
leanchecker Erdos372.Mertens exit=0 (19s)       leanchecker Erdos372.Sieve exit=0 (19s)
leanchecker Erdos372.Character exit=0 (19s)     leanchecker Erdos372.ChebyshevStep exit=0 (24s)
leanchecker Erdos372.MertensMod8 exit=0 (20s)   leanchecker Erdos372.Blocks exit=0 (26s)
leanchecker Erdos372.Density exit=0 (43s)
leanchecker Erdos372 (all modules in parallel) exit=137 (102s)   <- killed, out of memory; not a finding
```

   Without `--fresh`, `leanchecker` replays only the module's own declarations over its imports.
   It therefore does not cover Mathlib or formal-conjectures; the next check does.

2. `audit/Cone.lean` replays exactly the 48,263 constants of the cone (Lean core, Mathlib,
   Batteries, formal-conjectures, project) into `mkEmptyEnvironment` with `Environment.replay`:

```
[main] kernel replay of the whole cone from an empty environment: true
```

   So every declaration that the main theorems depend on has been accepted by the kernel from
   scratch, independently of how the `.olean` files were produced. The only trust left is the
   kernel itself and the three standard axioms. (`Replay` skips unsafe/partial constants; there
   are none in the cone.) A `leanchecker --fresh` run on the whole of Mathlib was not tried.

## (e) Faithfulness of the statement

Formal-conjectures at `599cfdf`, `FormalConjectures/ErdosProblems/372.lean`:

```lean
theorem erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite
```

Comparison with the project, from `audit/Faithfulness.lean`:

```
[statement] project erdos_372 vs formal-conjectures: identical
[statement] project erdos_372_official vs formal-conjectures: identical
[statement] constants in the formal-conjectures statement: #[And, Nat, instAddNat, instHAdd, instLTNat, instOfNatNat, GT.gt, HAdd.hAdd, Nat.maxPrimeFac, OfNat.ofNat, Set.Infinite, Set.ofPred]
[statement] project defines its own maxPrimeFac/Infinite? false
```

"identical" is `Expr` equality of the two types. The file also checks, by compilation,
`example : type_of% Erdos372.erdos_372 := Erdos372Project.erdos_372`. `erdos_372_official` is
stated with `type_of%`, and the project theorem `erdos_372` is written out again by hand: both
have the same type. No project definition appears in the statement.

Faithfulness to erdosproblems.com/372 (fetched 8 Dec 2026): "Let P(n) denote the largest prime
factor of n. There are infinitely many n such that P(n)>P(n+1)>P(n+2)." The formal statement is
this sentence, with `n : ℕ`.

`Nat.maxPrimeFac` (FormalConjecturesForMathlib, `Data/Nat/MaxPrimeFac.lean`):
`if n = 1 then 1 else n.primeFactorsList.getLastI`, with junk values `0 ↦ 0`, `1 ↦ 1`.
Checks in `audit/Faithfulness.lean` (all compile):

- `audit_isGreatest`: for `n ≥ 2`, `maxPrimeFac n` is the greatest element of `{p | p.Prime ∧ p ∣ n}`;
  `audit_eq`: for `n ≥ 2` it equals `sSup {p | p.Prime ∧ p ∣ n}`.
- `∀ n < 400, 2 ≤ n → maxPrimeFac n = audit_lpf n` by `decide +kernel`, where `audit_lpf` is an
  independent trial-division function written in the audit file.
- `audit_true_P`: the statement with the mathematical `P` (`sSup`) also holds, derived from
  `Erdos372Project.erdos_372` by removing the finite set `{0, 1}`. So the junk values at `0`
  and `1` cannot make the formal statement easier than the informal one. Axioms of
  `audit_true_P`: the three standard ones.
- Witness `n = 14` (`P(14)=7 > P(15)=5 > P(16)=2`) by `decide +kernel`; `#eval` lists the
  `n < 120` satisfying the condition: `[13, 14, 34, 37, 38, 43, 61, 62, 73, 79, 86, 94, 103, 118]`.

## (f) Source-level red flags

All Lean sources of the project (2098 lines in `lean/Erdos372/*.lean`, plus `Erdos372.lean`,
`Verify.lean`, `lakefile.toml`) were searched with `grep`; hits are listed.

- `axiom`, `sorry`, `admit`, `native_decide`, `unsafe`, `opaque`, `implemented_by`, `extern`,
  `macro`, `syntax`, `elab`, `notation`, `infix`, `run_cmd`, `initialize`, `set_option`,
  `attribute`, `instance`, `open Lean`, `#exit`, `@[...]`: no occurrence in code. The word
  `sorry` appears only in two comments (`Reduction.lean:159`, `Density.lean:153`, saying that
  the formal-conjectures proof is `sorry` and only its type is used), and `axiom` only in
  comments and in `#print axioms`.
- The only imports are `Mathlib`, `FormalConjectures.ErdosProblems.«372»`,
  `FormalConjecturesForMathlib.Data.Nat.MaxPrimeFac`, and the project modules. The only
  namespace is `Erdos372Project`; the only `open`s are `Finset`, `Nat` (in `Reduction.lean`),
  and `scoped ArithmeticFunction.vonMangoldt`. The statement does not depend on name
  resolution (see (e)).
- Non-ASCII characters: only mathematical symbols (`ℝ ℕ ∑ Λ χ ₈ ≤ ∈ ...`) and accented letters
  in author names in comments. `grep -P` for zero-width, bidirectional-control, no-break-space,
  BOM, tab and CR characters returns nothing.
- `Λ` and `χ` are Greek letters (checked: `χ` is U+03C7); `lakefile.toml` contains no scripts or
  options. The only `noncomputable` declarations are ordinary real-valued definitions.
- The cone check (c) shows no `opaque`, `unsafe` or `partial` constant from the project.

This does not replace (d): the kernel replay is what makes these searches non-critical.

## (g) What the CI guarantees

`.github/workflows/verification.yml`: `lake build` through `leanprover/lean-action@v1` (with the
Mathlib cache), then `scripts/check_axioms.sh`; a separate job runs the Python scripts. For
commit `d8db927` both jobs are `success`. Known limits:

- `check_axioms.sh` only looks at the 45 `#print axioms` of `lean/Verify.lean`. It does not
  compare the type of `erdos_372_official` with formal-conjectures (that is guaranteed by
  `type_of%` at compile time, which is enough), and it would not see a bad theorem that is not
  listed in `Verify.lean`. Since `erdos_372` is listed and the axioms of a theorem include those
  of its whole cone, this gap is harmless for the main theorem.
- No kernel re-check (`leanchecker`) in the CI.
- The actions are pinned to moving tags (`checkout@v7`, `setup-python@v7`, `lean-action@v1`),
  not to SHAs; the numerical job is not a proof check.

Negative controls for the script (`bash ../scripts/audit_check_axioms_neg.sh`, run in
throw-away directories with a different `Verify.lean`):

```
PASS  clean_control: exit=0 (expected 0); last line: OK: standard axioms only.
PASS  uses_sorry: exit=1 (expected non-zero); last line: FAILURE: a finished theorem uses sorry.
PASS  custom_axiom: exit=1 (expected non-zero); last line: FAILURE: non-standard axioms: bad
PASS  native_decide: exit=1 (expected non-zero); last line: FAILURE: non-standard axioms: t._native.native_decide.ax_1_1
PASS  missing_name: exit=1 (expected non-zero); last line:
PASS  unlisted_bad_theorem_GAP: exit=0 (expected 0); last line: OK: standard axioms only.
```

The last line documents the gap above: it passes by design.

## (h) Negative controls

Each kind of check was shown to be able to fail.

| Check | Control | Result |
|---|---|---|
| axiom/sorry detection in the cone (`Cone.lean`) | declarations using a custom axiom, `sorry`, `native_decide`, and formal-conjectures' own `Erdos372.erdos_372` | all flagged: `[audit_bad_axiom]`, `[sorryAx]`, `[..native_decide.ax_1_1]`, `[propext, sorryAx, Classical.choice, Quot.sound]` |
| kernel replay of the cone | tampered value of `triplet` (`True.intro`) | `kernel rejected: ... declaration type mismatch` |
| | tampered type of `not_isPeak_and_isPeak_succ` (`False`) | `kernel rejected: ... declaration type mismatch` |
| | `Nat.maxPrimeFac` removed from the cone | `kernel rejected: ... unknown constant 'Nat.maxPrimeFac'` |
| `leanchecker` (`audit_leanchecker_neg.sh`) | module with a false theorem added under `debug.skipKernelTC`; `lean` compiles it | `lean exit=0`, then `leanchecker AuditBad exit=1`, `declaration type mismatch, 'audit_false' has type Eq 1 1 ... expected Eq 1 2` |
| statement equality (`Faithfulness.lean`) | `≥` instead of `>`; offset `n + 3`; `Set.Finite`; `Nat.minFac` | all four `DIFFERENT`; the hand-typed correct statement is `identical` |
| semantics of `maxPrimeFac` | `∀ n < 400, maxPrimeFac n = Nat.minFac n` | refuted by `decide +kernel` |
| `check_axioms.sh` | see (g) | exit 1 on sorry, custom axiom, native_decide, missing name |

## Residual trust and what was not checked

- The Lean kernel and compiler of `v4.33.1`, and the elan toolchain binaries (version and commit
  only). `leanchecker`/`Replay` are Lean's own tools, not an external checker such as
  `lean4lean` or `nanoda`: a kernel bug would not be detected. No second kernel was run.
- The statement of formal-conjectures is trusted as the formalization of the problem (I checked
  it against the text of the problem and the definition of `maxPrimeFac`, not against Balog's
  paper).
- A full `leanchecker --fresh` of the umbrella module (all of Mathlib in a fresh environment)
  was not run; the cone replay covers everything the theorem uses.
- Mathlib and formal-conjectures were not rebuilt from source (only the project was); the
  cone replay makes this unnecessary for soundness.
- The mathematics of the article, the Python scripts, the novelty with respect to Balog (2001),
  the README claims about AI usage, and the Palomar/formal-conjectures submission were out of
  scope.

## Findings and recommendations

No finding affects the correctness of `Erdos372Project.erdos_372`.

1. (minor) The CI does not re-check the kernel and does not state the type equality as a
   separate step. Suggested: add `bash ../scripts/audit.sh` (about 6 minutes) or at least
   `lake env lean audit/Cone.lean` as a CI step.
2. (minor) `check_axioms.sh` depends on a hand-maintained list in `Verify.lean`; it is enough for
   the main theorems, but a bad theorem outside the list would pass. The cone check in
   `audit/Cone.lean` has no such list.
3. (minor) GitHub Actions are referenced by tags, not by commit SHA. The commits behind the tags
   at the time of the audit: `checkout@v7` `3d3c42e5aac5`, `setup-python@v7` `6d4fd22b2046`,
   `lean-action@v1` `ba3fdfe5c447`.
4. (info) According to `CLAUDE.md`, the Palomar rules need a newer toolchain than `v4.33.1`; the
   audit was done with the pinned `v4.33.1`, so a toolchain bump would require repeating it.
