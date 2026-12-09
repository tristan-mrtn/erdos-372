# Instructions for Claude (Claude Code or any other session)

## Rules

- Before starting, read this file in full, then the README and the article `docs/erdos-372.tex` (or `docs/erdos-372.pdf`).
- Language: talk to Tristan in French, briefly. Everything written into the repository is in English: code, Lean names, comments, scripts and their output, CI, documentation, commit messages, PR titles and descriptions.
- One branch and one pull request per task. Never commit to `main` and never merge a PR: Tristan opens and merges every PR.
- Record each attempt (what was tried, result, next idea) in the description of its PR. The research journal and the plan up to the cleanup are in the git history (`docs/journal.md` and `docs/plan.md` at commit `db7db4e`).
- Lean: never change the statement of `erdos_372` without saying so explicitly. It must keep exactly the type of `Erdos372.erdos_372` from formal-conjectures, checked through `type_of%`. No `sorry` and no new axiom. Every finished theorem is listed in `lean/Verify.lean` (`#print axioms`), and `scripts/check_axioms.sh`, run by the CI, fails on `sorryAx` or on any axiom other than `propext`, `Classical.choice` and `Quot.sound`.
- Every non-trivial mathematical claim is tested numerically (`scripts/`) before it is formalized.
- Keep the article `docs/erdos-372.tex` in step with the Lean files: statements, constants, and the section and lemma numbers that the Lean headers and the scripts cite. Rebuild `docs/erdos-372.pdf` with `latexmk -pdf` after every change.
- Keep the blueprint (`blueprint/src/content.tex`) in step with the article and the Lean names: in Sections 1 and 3 to 9, the same statements, numbers and labels as the article. `blueprint/README.md` explains how to build and check it.
- No paid API call (Fable or any other model through the Anthropic API): prepare the material, and Tristan runs it.
- Commits: author `Tristan Martin <tristan.mrtn.pro@gmail.com>`, without a `Co-Authored-By` line. Claude's role is credited in the header of each proof file, in the README and in PR descriptions.
- After each contribution, state the AI usage in the PR description (date, tool, exact model, effort, role, verification) and keep the "Use of AI" section of the README accurate. The AI usage registry up to the cleanup, with the costs of the Fable batches, is in the git history (`docs/ai-usage.md` at commit `db7db4e`).

## Status on 8 December 2026 (after the cleanup)

**The Lean proof is complete and unconditional.** `Erdos372Project.erdos_372` and `Erdos372Project.erdos_372_official` depend only on `propext`, `Classical.choice` and `Quot.sound`. The second theorem has exactly the type of `Erdos372.erdos_372` from formal-conjectures `599cfdf`, of which only the type is used. The first complete proof is commit `f623d6a` (2026-12-07 23:41 UTC), merged into `main` as `b20430f` (#23).

The proof works in the family n = x² − 2, where n + 1 = (x − 1)(x + 1) and n + 2 = x². Fable found it in round 1. The family is Balog's (2001); the possible novelty is that no sieve method is needed, which remains to be checked against Balog's paper.

| File | PR | Content | Article |
|---|---|---|---|
| `Reduction.lean` | #12 | Peaks of P are never adjacent; triplet lemma; `DensityHypothesis → erdos_372`, also with the official type | § 3 |
| `Mertens.lean` | #14 | Mertens' first theorem: Σ_{p ≤ n} log p / p ≤ log n + log 4, and the lower bound | § 4.1 |
| `Character.lean` | #17 | χ₈ as a real function (`chi`), Abel summation, partial sums of L(1, χ₈) at least 1/3 | § 4.2 |
| `MertensMod8.lean` | #18 | Σ_{d ≤ N} (1 + χ₈(d)) Λ(d)/d ≤ log N + 7 log 4 + 34 (Lemma 4.9) | § 4.3, 4.4 |
| `Roots.lean` | #19 | Roots of x² ≡ 2 modulo p^j, N_X(d) ≤ 2(⌊X/d⌋ + 1), local bound | § 5 |
| `Sieve.lean` | #20 | Finite sieve: #{x ∈ [3, X] : no q ∈ S divides x² − 2} ≤ X exp(−2 Σ 1/q) + ∏ q | § 6 |
| `ChebyshevStep.lean` | #21 | Smooth part `sm`, and (★): X log X − C X + Σ_{x ∈ A} sm ≤ 2 log X · \|A\| | § 7 |
| `Blocks.lean` | #22 | For every K, a finite set S of primes q ≡ ±1 (mod 8), all > K, with Σ 1/q ≥ 1 | § 8 |
| `Density.lean` | #23 | `densityHypothesis_holds`, then `erdos_372` and `erdos_372_official` | § 9 |

The CI passed at the first try for #12, #14, #17, #18, #19, #20, #22 and #23, and at the second try for #21.

## Cleanup (done, #25 to #28)

Decided by Tristan on 8 December 2026, after the complete proof:

- #25: Track A (the conditional proof from Maynard's theorem) and the Fable material removed; they remain at commit `d20e247`.
- #26: no warning left in the CI logs (dead `first` alternatives, `push_neg`, Node.js 20 actions). The 13 git `hint:` lines of `actions/checkout` remain; they contain no `warning:` and could be silenced with git configuration passed as environment variables to the checkout step, if Tristan wants it.
- #27: Lean code in English (files, namespace, declarations, comments).
- #28: scripts, CI and documentation in English; then the publication layout decided by Tristan: `docs/` only holds the article (LaTeX and PDF), the README focuses on the formalization, Apache-2.0 license. The English research journal, plan, literature notes and AI usage registry are at commit `db7db4e`.

The renames below help to read the history before the cleanup.

| Kind | Old name | New name |
|---|---|---|
| Lean file | `lean/Erdos372/PisteB.lean` | `lean/Erdos372/Reduction.lean` |
| Lean file | `lean/Erdos372/Caractere.lean` | `lean/Erdos372/Character.lean` |
| Lean file | `lean/Erdos372/Racines.lean` | `lean/Erdos372/Roots.lean` |
| Lean file | `lean/Erdos372/Crible.lean` | `lean/Erdos372/Sieve.lean` |
| Lean file | `lean/Erdos372/Tchebychev.lean` | `lean/Erdos372/ChebyshevStep.lean` |
| Lean file | `lean/Erdos372/Blocs.lean` | `lean/Erdos372/Blocks.lean` |
| Lean file | `lean/Erdos372/Densite.lean` | `lean/Erdos372/Density.lean` |
| Lean file | `lean/Verif.lean` | `lean/Verify.lean` |
| Namespace | `Erdos372Projet` | `Erdos372Project` |
| Script | `scripts/verif_axiomes.sh` | `scripts/check_axioms.sh` |
| Script | `scripts/verifie_m2_moins_2.py` | `scripts/check_x2_minus_2.py` |
| Script | `scripts/verifie_mertens_mod8.py` | `scripts/check_mertens_mod8.py` |
| Script | `scripts/verifie_racines.py` | `scripts/check_roots.py` |
| Script | `scripts/verifie_crible.py` | `scripts/check_sieve.py` |
| Script | `scripts/verifie_tchebychev.py` | `scripts/check_chebyshev_step.py` |
| Script | `scripts/verifie_blocs.py` | `scripts/check_blocks.py` |
| Script | `scripts/verifie_densite.py` | `scripts/check_density.py` |
| Document | `docs/etat-de-l-art.md` | `docs/literature.md`, then removed (#28) |
| Document | `docs/usage-ia.md` | `docs/ai-usage.md`, then removed (#28) |

| File | Old declaration | New declaration |
|---|---|---|
| `Reduction` | `EstPic` | `IsPeak` |
| `Reduction` | `pas_deux_pics_consecutifs` | `not_isPeak_and_isPeak_succ` |
| `Reduction` | `existe_non_pic` | `exists_not_isPeak` |
| `Reduction` | `HypDensite` | `DensityHypothesis` |
| `Reduction` | `erdos_372_of_densite` | `erdos_372_of_densityHypothesis` |
| `Reduction` | `erdos_372_of_densite_enonce_officiel` | `erdos_372_of_densityHypothesis_official` |
| `Mertens` | `mertens_maj` | `mertens_upper` |
| `Mertens` | `mertens_min_pred` | `mertens_lower_pred` |
| `Character` | `tabChi` | `chiTable` |
| `Character` | `abs_tabChi_le` | `abs_chiTable_le` |
| `Character` | `tabChi_succ` | `chiTable_succ` |
| `Roots` | `racines` | `rootsUpTo` |
| `Roots` | `mem_racines` | `mem_rootsUpTo` |
| `Roots` | `card_racines_pow_le` | `card_rootsUpTo_pow_le` |
| `Roots` | `card_racines_two_le` | `card_rootsUpTo_two_le` |
| `Roots` | `card_racines_two_pow` | `card_rootsUpTo_two_pow` |
| `Roots` | `card_racines_le` | `card_rootsUpTo_le` |
| `Roots` | `card_racines_le_two` | `card_rootsUpTo_le_two` |
| `Roots` | `vonMangoldt_mul_card_racines_le` | `vonMangoldt_mul_card_rootsUpTo_le` |
| `Roots` | `card_non_racines_le` | `card_nonRoots_le` |
| `Sieve` | `bonsResidus` | `goodResidues` |
| `Sieve` | `card_bonsResidus_le` | `card_goodResidues_le` |
| `Sieve` | `card_crible_le` | `card_sieve_le` |
| `Sieve` | `card_crible_le_reel` | `card_sieve_le_real` |
| `Sieve` | `card_crible_le_exp` | `card_sieve_le_exp` |
| `ChebyshevStep` | `poidsLisse` | `smoothWeight` |
| `ChebyshevStep` | `poidsLisse_nonneg` | `smoothWeight_nonneg` |
| `ChebyshevStep` | `poidsLisse_le` | `smoothWeight_le` |
| `ChebyshevStep` | `ensA` | `setA` |
| `ChebyshevStep` | `etoile` | `star_inequality` |
| `Blocks` | `blocQ` | `blockPrimes` |
| `Blocks` | `mem_blocQ` | `mem_blockPrimes` |
| `Blocks` | `sum_bloc_ge` | `sum_block_ge` |
| `Blocks` | `sum_bloc_le` | `sum_block_le` |
| `Blocks` | `bloc_ge` | `block_ge` |
| `Blocks` | `terme_premier_le` | `prime_term_le` |
| `Blocks` | `terme_non_premier_le` | `nonprime_term_le` |
| `Blocks` | `exists_ensemble_aux` | `exists_primeSet_aux` |
| `Blocks` | `exists_ensemble` | `exists_primeSet` |
| `Density` | `hypDensite` | `densityHypothesis_holds` |
| `Density` | `erdos_372_enonce_officiel` | `erdos_372_official` |

The local names `hgrand`, `hpic` and `hxpic` became `hbig`, `hpeak` and `hxpeak`, and the flag `--rapide` of the scripts became `--quick`.

## Methods that worked

- **Compiling.** Lean cannot be installed in a Claude session: the network blocks the installer and the Mathlib cache. Compile through the CI of the PR, which takes about 2 minutes; it only runs once Tristan has opened the PR. On failure, the CI copies the Lean errors into a comment on the PR. GitHub's MCP tools failed ("header mismatch"), so use the REST API:
  - `gh api repos/tristan-mrtn/erdos-372/commits/<sha>/check-runs`;
  - `gh api repos/tristan-mrtn/erdos-372/actions/jobs/<id>/logs` for warnings and the `#print axioms` output;
  - `gh api repos/tristan-mrtn/erdos-372/issues/<n>/comments`;
  - `gh api "repos/tristan-mrtn/erdos-372/pulls?state=all&head=tristan-mrtn:<branch>"`.

  The GraphQL API behind `gh pr …` is blocked, and `gh api` only reaches this repository. For other public repositories (for example to check action versions), use `git ls-remote` or `git clone --depth 1`.
- **Pushing.** Push with `git -c push.negotiate=true push -u origin <branch>`. GitHub tools cannot create or edit a PR (error 403): give Tristan a prefilled `compare` link (`?quick_pull=1&title=…&body=…`, URL-encoded), with the AI usage in the description.
- **Stacked PRs.** Tristan merges PRs with merge commits, so a branch started from the branch of a PR that is merged since then needs no rebase: the PR shows only its own commits. Force pushes are refused in Claude sessions; do not rewrite a pushed branch.
- **Checking names.** Before writing, check the exact name and statement of every Mathlib lemma in its sources, at the commit pinned in `lean/lake-manifest.json` (Mathlib `0df444a`, v4.33.1; formal-conjectures `599cfdf`). A shallow partial fetch is enough: `git init`, `git fetch --depth 1 --filter=blob:none origin <full sha>`, `git sparse-checkout set Mathlib`, `git checkout FETCH_HEAD`. For core lemmas, do the same with `leanprover/lean4` at tag `v4.33.1` (`src/Init`).
- **Pitfalls seen in CI:**
  - on `if ¬ p then … else …`, `split_ifs` produces the cases in an unexpected order: close with `split_ifs <;> …`;
  - formal-conjectures' linter `linter.style.moduleDocstring` allows a single `/-! … -/` block per file that imports formal-conjectures (directly or through `Reduction.lean`): write section titles as regular comments `/- ### … -/`;
  - `push_neg` is deprecated: use `push Not`;
  - a theorem named `star` clashes with `Star.star`.
- **Article.** The references live in `docs/erdos-372.bib`, typeset with `amsplain` (the AMS style installed in Claude sessions; there is no `biber`). `amsplain` ignores the fields `url` and `doi`: give the addresses that a reader needs in `note`. Build in a scratch copy with `latexmk -pdf`, which runs BibTeX, and compare the warnings of the log with those of `main` (two underfull boxes and one font-expansion warning are known).
- **Defensive writing:**
  - `calc` with explicit terms rather than long chains of `rw`;
  - `linarith` or `nlinarith` for linear steps (they expand products into monomials), `ring` for identities, divisions included;
  - type ascriptions on `if_pos (Or.inl h : p ∨ q)`;
  - the body of `∑ x ∈ s, …` stops before `+` and `−`: add parentheses.

  Use `first | … | …` only while a name is uncertain. Once the CI has passed, keep only the alternative that ran: the linter flags every dead alternative.

## Open points

- Human review of the proof, from the article `docs/erdos-372.pdf`.
- Novelty with respect to Balog (2001, Studia Sci. Math. Hungar. 38, 45–50, DOI 10.1556/sscmath.38.2001.1-4.3): read the paper if Tristan gets it, and do not commit it. Read also the recent preprints of Z. Yang on the largest prime factors of consecutive integers (arXiv:2607.16032, arXiv:2610.23280, arXiv:2611.25495).
- Track C (Palomar registry, then formal-conjectures):
  - Done: the proof is registered as `PALOMAR-2026-12-09-000012` (https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000012), on 9 December 2026, from the separate repository tristan-mrtn/erdos-372-palomar at `258cbcd`. That repository ports the proof to Lean v4.36.0, Mathlib `fc4f59e` and the module system, as Palomar requires (PalomarRegistry/PalomarPolicy, `CONTRIBUTING.md`). Its `Challenge.lean` copies the statement of `erdos_372` verbatim, but with Mathlib's `Nat.maxPrimeFac` (`n.primeFactorsList.getLastD n`). `Erdos372Project.maxPrimeFac_eq_formalConjectures` proves that it agrees with formal-conjectures' definition.
  - Remaining: a PR to google-deepmind/formal-conjectures that only adds `formal_proof using lean4 at "https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000012"` to the attributes of `erdos_372`. Tristan signs the Google CLA and opens it. Its commit has no `Co-Authored-By` line, because Google's CLA check also looks at co-authors. First check that `372.lean` and `FormalConjecturesForMathlib/Data/Nat/MaxPrimeFac.lean` are unchanged on its `main` since `599cfdf` (still true at `201c9bd` on 9 December 2026).
- Justin Sun prize, entry JSP-000307 (listed as "Lean proof: No"; priority goes to the first commit of a complete proof). Our first complete proof is commit `f623d6a` (2026-12-07 23:41 UTC), merged into `main` as `b20430f`.
