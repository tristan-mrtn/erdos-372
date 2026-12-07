# Instructions for Claude (Claude Code or any other session)

## Rules

- Before starting, read this file in full, then `docs/plan.md`, the end of `docs/journal.md` and `docs/etat-de-l-art.md` (renamed `docs/literature.md` by cleanup PR 4).
- Language: talk to Tristan in French, briefly. Everything written into the repository is in English: code, Lean names, comments, scripts and their output, CI, documentation, commit messages, PR titles and descriptions. Files still in French are translated by the cleanup below.
- One branch and one pull request per task. Never commit to `main` and never merge a PR: Tristan opens and merges every PR.
- Keep `docs/journal.md` up to date after each attempt (what was tried, result, next idea) before moving on.
- Lean: never change the statement of `erdos_372` without saying so explicitly. It must keep exactly the type of `Erdos372.erdos_372` from formal-conjectures, checked through `type_of%`. No `sorry` and no new axiom. Every finished theorem is listed in `lean/Verif.lean` (`#print axioms`), and `scripts/verif_axiomes.sh`, run by the CI, fails on `sorryAx` or on any axiom other than `propext`, `Classical.choice` and `Quot.sound`.
- Every non-trivial mathematical claim is tested numerically (`scripts/`) before it is formalized.
- No paid API call (Fable or any other model through the Anthropic API): prepare the material, and Tristan runs it.
- Commits: author `Tristan Martin <tristan.mrtn.pro@gmail.com>`, without a `Co-Authored-By` line. Claude's role is credited in the header of each proof file, in the README and in PR descriptions.
- After each contribution, add a row to the AI usage registry (`docs/usage-ia.md`, renamed `docs/ai-usage.md` by cleanup PR 4: date, PR, tool, exact model, effort, role, verification), and repeat it in the PR description.

## Status on 8 December 2026 (after PR #23)

**The Lean proof is complete and unconditional.** In the CI of PR #23, `Erdos372Projet.erdos_372` and `Erdos372Projet.erdos_372_enonce_officiel` depend only on `propext`, `Classical.choice` and `Quot.sound`. The second theorem has exactly the type of `Erdos372.erdos_372` from formal-conjectures `599cfdf`, of which only the type is used. The CI passed at the first try, on commit `f623d6a` (2026-12-07 23:41 UTC), merged into `main` as `b20430f` (23:45 UTC).

The proof works in the family n = x² − 2, where n + 1 = (x − 1)(x + 1) and n + 2 = x². Fable found it in round 1. The family is Balog's (2001); the possible novelty is that no sieve method is needed, which remains to be checked against Balog's paper.

| File (current name) | PR | Content |
|---|---|---|
| `PisteB.lean` | #12 | Peaks of P are never adjacent; triplet lemma; `HypDensite → erdos_372`, also with the official type |
| `Mertens.lean` | #14 | Mertens' first theorem: Σ_{p ≤ n} log p / p ≤ log n + log 4, and the lower bound |
| `Caractere.lean` | #17 | χ₈ as a real function (`chi`), Abel summation, partial sums of L(1, χ₈) at least 1/3 |
| `MertensMod8.lean` | #18 | Σ_{d ≤ N} (1 + χ₈(d)) Λ(d)/d ≤ log N + 7 log 4 + 34 (lemma 6) |
| `Racines.lean` | #19 | Roots of x² ≡ 2 modulo p^j, N_X(d) ≤ 2(⌊X/d⌋ + 1), local bound |
| `Crible.lean` | #20 | Finite sieve: #{x ∈ [3, X] : no q ∈ S divides x² − 2} ≤ X exp(−2 Σ 1/q) + ∏ q |
| `Tchebychev.lean` | #21 | Smooth part `sm`, and (★): X log X − C X + Σ_{x ∈ A} sm ≤ 2 log X · \|A\| |
| `Blocs.lean` | #22 | For every K, a finite set S of primes q ≡ ±1 (mod 8), all > K, with Σ 1/q ≥ 1 |
| `Densite.lean` | #23 | `hypDensite`, then `erdos_372` and `erdos_372_enonce_officiel` |

The CI passed at the first try for #12, #14, #17, #18, #19, #20, #22 and #23, and at the second try for #21.

## Current task: cleanup, in 4 PRs

Goal: a clean repository, entirely in English, with only the unconditional proof, its numerical checks, the CI and the documentation, and without any warning in the CI logs. Do the PRs in this order. Start each one from the latest `main`; if the previous PR is not merged yet, branch from its branch and rebase onto `main` once it is merged. Never rewrite git history: deleted files must stay available in it. For each PR: a journal entry, a registry row, a prefilled compare link for Tristan, and a check of the full CI log by yourself.

### Cleanup PR 1: remove superfluous material (branch `cleanup/remove`)

Tristan decided on 8 December 2026 to remove the following.

- **Track A** (conditional proof from Maynard's hypothesis, PR #4):
  - Lean files: `lean/Erdos372/Conditional.lean`, `lean/Erdos372/Lemme6.lean`, `lean/Erdos372/Lemme8.lean`, and their imports in `lean/Erdos372.lean`;
  - their entries in `lean/Verif.lean`: `lemme6`, `lemme8`, `erdos_372_of_maynard`, `erdos_372_of_maynard_enonce_officiel`, and the sentence about `HypMaynard` in its docstring;
  - the note `docs/note/` (`README.md`, `hypothese-maynard.tex`, `hypothese-maynard.pdf`);
  - the script `scripts/verifie_kim.py`.
- **Fable material**:
  - the whole `fable/` directory: dossiers of rounds 1 and 2, `tours/`, `lot.py`, `test_lot.py`, `lots/`, `resultats/`, `journal.csv`, `donnees/`, `README.md`;
  - `scripts/explore_familles.py`, which only produced data for the round 1 dossier.
- **CI**: remove the steps that run `scripts/verifie_kim.py`, `scripts/explore_familles.py` and `fable/test_lot.py`, and the step `pip install sympy`. After the deletion, no script imports sympy; check it with `grep -rn "sympy\|numpy" scripts/`.
- **Keep a trace.** The registry rows stay. Before deleting anything, note the output of `git rev-parse origin/main`: that commit keeps every removed file (`git show <commit>:fable/...`). Then add a section "Removed material", in English, to `docs/usage-ia.md`, with:
  - that commit and the list of removed paths;
  - the four Fable batches, with costs taken from `fable/journal.csv`:

    | Batch | Model | Cost | Result |
    |---|---|---|---|
    | `msgbatch_0181LzvDC1qmfEKP2ozNAqVe` | Sonnet 5.5 (circuit test) | $0.06 | Circuit check only |
    | `msgbatch_01C3vaTtgmPbsiJrzkG4UKHh` | Fable 5.2, round 1 at 64,000 tokens | $6.45 | No written answer |
    | `msgbatch_01WVAqFMQ3z7Etdihiz7tfe1` | Fable 5.2, round 1 at 128,000 tokens | $9.93 | 4 answers out of 5, all with the x² − 2 proof |
    | `msgbatch_01LyWkzVyEsgo9hcqHDtyc4r` | Fable 5.2, round 2 | $2.74 | Cold critique and Lean plan, used for steps 3a to 3e |

    Total: $19.18.
- **References.** Remove every remaining reference to the deleted paths, except in historical journal entries, which stay as they are. Find them with `git grep -n -E "fable/|Lemme6|Lemme8|Conditional|HypMaynard|maynard|verifie_kim|explore_familles|docs/note"`:
  - the README: Track A row and verification section;
  - `docs/plan.md`;
  - the principles of `docs/usage-ia.md`;
  - `docs/etat-de-l-art.md`;
  - script docstrings;
  - Lean file headers: the AI credits keep naming the Fable rounds, without paths.

  Kim (2020) and Maynard stay in the bibliography as references.
- **Acceptance**: green CI, and the `#print axioms` output unchanged apart from the removed Track A lines.

### Cleanup PR 2: no warnings (branch `cleanup/warnings`)

**Lean warnings.** Below is the exhaustive list, from the Lean build log of PR #23 (job `147074830302`). It covers every module, because modules restored from the cache replay their stored warnings (`⚠ Replayed`):

| Location | Warning | Keep |
|---|---|---|
| `PisteB.lean:47`, `:48` | Dead alternatives of `first`, in `maxPrimeFac_ne_succ` | `exact (Nat.dvd_add_right h1).mp h2` |
| `PisteB.lean:69` | Dead alternative, in `triplet` | `nlinarith` |
| `PisteB.lean:101` | `push_neg` is deprecated, in `existe_non_pic` | `push Not`, or a rewrite without it |
| `PisteB.lean:121` | Dead alternative, in `existe_non_pic` | `exact Finset.card_le_card_of_injOn …` |
| `Mertens.lean:63` | Dead alternative | `rw [div_le_iff₀ hp']` |
| `Mertens.lean:73`, `:74` | Dead alternatives | `decide` |
| `MertensMod8.lean:87` | Dead alternative | `rw [Chebyshev.psi, Nat.floor_natCast]` |
| `MertensMod8.lean:177` | Dead alternative | The first alternative, `rw [← ArithmeticFunction.sum_Ioc_mul_zeta_eq_sum Λ N] …` |
| `MertensMod8.lean:189` | Dead alternative | `rw [Finset.sum_const, Nat.card_Ioc, Nat.sub_zero, nsmul_eq_mul]` |

For each dead alternative, remove the `first | … | …` combinator and keep only the alternative that ran.

**CI warnings.**
- `Node.js 20 is deprecated` is raised by `actions/checkout@v4` and `actions/setup-python@v5`. Move to `actions/checkout@v7` and `actions/setup-python@v7`; both run on `node24`, as checked on 8 December 2026. `leanprover/lean-action@v1`, a composite action, raises no warning.
- The `[DEP0040] punycode` deprecation messages and the git `hint:` lines come from inside third-party actions and the runner. Check whether the upgrade removes them. If it does not, they cannot be fixed from this repository: say so in the journal and in the PR description.

**Acceptance**: in the CI logs of the PR, no `warning:` line and no `⚠` for any `Erdos372.*` module, no `##[warning]` annotation, and the same axioms output. Check with `gh api repos/tristan-mrtn/erdos-372/actions/jobs/<id>/logs | grep -n -i "warn\|⚠"`.

### Cleanup PR 3: Lean code in English (branch `cleanup/lean-english`)

- **Translation.** Translate every docstring and comment under `lean/` into English. Keep the mathematical content and the AI credits in the file headers, translated.
- **Renames.** Rename the files, the namespace, the declarations and the French local names (`hgrand` becomes `hbig`, `hpic` and `hxpic` become `hpeak` and `hxpeak`) as in the tables below. Update the imports, `lean/Erdos372.lean` and the `#print axioms` list. Rename `lean/Verif.lean` to `lean/Verify.lean` and `scripts/verif_axiomes.sh` to `scripts/check_axioms.sh`, and update that script, the CI step and every reference.
- **No statement changes**: only names change. `erdos_372_official` must still be stated as `type_of% Erdos372.erdos_372`.
- **One module docstring per file.** A file that imports formal-conjectures (directly, or through `Reduction.lean`) may contain only one `/-! … -/` block; otherwise formal-conjectures' linter `linter.style.moduleDocstring` warns. Write section titles as regular comments, `/- ### … -/`, in every file for uniformity.
- **Acceptance**: green CI, no warning, and a `#print axioms` output that lists exactly the renamed theorems, with standard axioms only.

### Cleanup PR 4: scripts, CI and documentation in English (branch `cleanup/docs-english`)

- **Scripts**: rename them as in the tables below; translate docstrings, comments and printed output; rename the flag `--rapide` to `--quick`. The checks and the numbers stay the same. Run each script in quick and full mode before pushing.
- **CI** (`.github/workflows/verification.yml`): workflow, job and step names, the text of the PR comment posted on failure, and the script paths.
- **Documentation**:
  - translate `docs/journal.md` and `docs/plan.md` in full (Tristan's decision);
  - translate `docs/etat-de-l-art.md` into `docs/literature.md`;
  - translate `docs/usage-ia.md` into `docs/ai-usage.md`, keeping and translating the registry rows, with numbers unchanged;
  - rewrite `README.md` in English: the statement; the status (unconditional Lean proof complete, human review pending); how to verify; the layout; a summary of AI usage;
  - in historical entries that name deleted paths, add the commit where those paths remain.
- **Final check** over the tracked files:
  - no French left, except proper names, quotations and bibliographic titles. Check with `git grep -n -P "[àâçéèêëîïôûùüÿœÀÂÇÉÈÊËÎÏÔÛÙÜŒ«»]"`, plus a scan for common French words (` le `, ` la `, ` les `, ` des `, ` est `, ` une `, ` pour `, ` avec `);
  - no reference to an old name: grep each old name of the tables.
- Then update the status section of this file: cleanup done, with the list of its PRs.

### Rename tables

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
| Document | `docs/etat-de-l-art.md` | `docs/literature.md` |
| Document | `docs/usage-ia.md` | `docs/ai-usage.md` |

`Mertens.lean`, `MertensMod8.lean`, `lean/Erdos372.lean`, `docs/journal.md` and `docs/plan.md` keep their names.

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

All other names are already English and stay: `erdos_372`, `triplet`, `chi`, `Lchi`, `fChi`, `sm`, `sum_sm_le`, and so on. Do not use the name `star`, which clashes with `Star.star`.

## Methods that worked

- **Compiling.** Lean cannot be installed in a Claude session: the network blocks the installer and the Mathlib cache. Compile through the CI of the PR, which takes about 2 minutes. On failure, the CI copies the Lean errors into a comment on the PR. GitHub's MCP tools failed ("header mismatch"), so use the REST API:
  - `gh api repos/tristan-mrtn/erdos-372/commits/<sha>/check-runs`;
  - `gh api repos/tristan-mrtn/erdos-372/actions/jobs/<id>/logs` for warnings and the `#print axioms` output;
  - `gh api repos/tristan-mrtn/erdos-372/issues/<n>/comments`;
  - `gh api "repos/tristan-mrtn/erdos-372/pulls?state=all&head=tristan-mrtn:<branch>"`.

  The GraphQL API behind `gh pr …` is blocked, and `gh api` only reaches this repository. For other public repositories (for example to check action versions), use `git ls-remote` or `git clone --depth 1`.
- **Pushing.** Push with `git -c push.negotiate=true push -u origin <branch>`. GitHub tools cannot create or edit a PR (error 403): give Tristan a prefilled `compare` link (`?quick_pull=1&title=…&body=…`, URL-encoded), with the AI usage in the description.
- **Checking names.** Before writing, check the exact name and statement of every Mathlib lemma in its sources, at the commit pinned in `lean/lake-manifest.json` (Mathlib `0df444a`, v4.33.1; formal-conjectures `599cfdf`). A partial clone is enough: `git clone --filter=blob:none --no-checkout`, then `git sparse-checkout set Mathlib` and `git checkout 0df444a`. For core lemmas, use a partial clone of `leanprover/lean4` at tag `v4.33.1` (`src/Init`).
- **Pitfalls seen in CI:**
  - on `if ¬ p then … else …`, `split_ifs` produces the cases in an unexpected order: close with `split_ifs <;> …`;
  - formal-conjectures' module docstring linter (see PR 3);
  - `push_neg` is deprecated;
  - a theorem named `star` clashes with `Star.star`.
- **Defensive writing:**
  - `calc` with explicit terms rather than long chains of `rw`;
  - `linarith` or `nlinarith` for linear steps (they expand products into monomials), `ring` for identities, divisions included;
  - type ascriptions on `if_pos (Or.inl h : p ∨ q)`;
  - the body of `∑ x ∈ s, …` stops before `+` and `−`: add parentheses.

  Use `first | … | …` only while a name is uncertain. Once the CI has passed, keep only the alternative that ran: the linter flags every dead alternative.

## After the cleanup (open points)

- Human review of the proof. A paper version can be written from the Lean files.
- Novelty with respect to Balog (2001, Studia Sci. Math. Hungar. 38, 45–50, DOI 10.1556/sscmath.38.2001.1-4.3): read the paper if Tristan gets it, and do not commit it.
- Track C: a PR to google-deepmind/formal-conjectures removing the `sorry` of `erdos_372`, following their contribution rules.
- Justin Sun prize, entry JSP-000307 (listed as "Lean proof: No"; priority goes to the first commit of a complete proof). Our first complete proof is commit `f623d6a` (2026-12-07 23:41 UTC), merged into `main` as `b20430f`.
