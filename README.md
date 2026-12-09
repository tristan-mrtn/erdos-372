# Erdős problem #372 in Lean

[![Verification](https://github.com/tristan-mrtn/erdos-372/actions/workflows/verification.yml/badge.svg)](https://github.com/tristan-mrtn/erdos-372/actions/workflows/verification.yml)
[![Blueprint](https://github.com/tristan-mrtn/erdos-372/actions/workflows/blueprint.yml/badge.svg)](https://github.com/tristan-mrtn/erdos-372/actions/workflows/blueprint.yml)

A complete Lean 4 formalization of an elementary proof that there are infinitely many integers $n$ with

$$P(n) > P(n+1) > P(n+2),$$

where  $P(n)$ is the largest prime factor of  $n$ . Erdős and Pomerance asked this question in 1978 ([Erdős problem #372](https://www.erdosproblems.com/372)); Balog answered it in 2001 with sieve methods. The proof formalized here only uses Chebyshev-type and Mertens-type estimates, the supplementary law of quadratic reciprocity for 2 and the Chinese remainder theorem.

## Main theorem

```lean
theorem Erdos372Project.erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite

theorem Erdos372Project.erdos_372_official : type_of% Erdos372.erdos_372
```

The statement is the one of [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) (`FormalConjectures/ErdosProblems/372.lean`), where the problem is stated but left as `sorry`. The second theorem checks with `type_of%` that our statement has exactly its type; only the type is used. Both theorems, and the 43 other finished theorems listed in [`lean/Verify.lean`](lean/Verify.lean), depend only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`.

**Status.** The formal proof is complete and checked by the CI on every change. An independent audit of the formalization, by an AI model that took no part in the proof, is in [`AUDIT.md`](AUDIT.md): it found no defect affecting the theorem, and its first finding, the absence of a kernel re-check in the CI, is addressed by [`scripts/replay_kernel.sh`](scripts/replay_kernel.sh), now run by the CI. The mathematical argument has not yet been reviewed by a human expert.

**Palomar registry.** A port of the proof to Lean v4.36.0 and the module system, in [tristan-mrtn/erdos-372-palomar](https://github.com/tristan-mrtn/erdos-372-palomar), is registered on the [Palomar registry](https://palomar-registry.org/) as [PALOMAR-2026-12-09-000012](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000012), at revision `258cbcd`. Palomar checked it with the con-ron and nanoda kernels, which allow only the three standard axioms. Its `Challenge.lean` states `erdos_372` with Mathlib's `Nat.maxPrimeFac`, and the entry proves that this definition agrees with the one of formal-conjectures.

## The proof in short

Take  $n = x^2 - 2$ , so that  $n + 1 = (x-1)(x+1)$  and  $n + 2 = x^2$ . Call  $x$  a  *peak*  if  $P(x)$  is larger than both  $P(x-1)$ and $P(x+1)$ . If  $x \ge 3$  is not a peak and  $x^2 - 2$  has a prime factor larger than  $x + 1$ , then  $n = x^2 - 2$  is a solution. Two peaks are never adjacent, so it is enough that, for all large  $X$ , more than half of the integers  $x \in [3, X]$  have a prime factor of  $x^2 - 2$  larger than  $X + 1$ .

This density statement comes from Chebyshev's argument on  $\prod_{x \le X} (x^2 - 2)$ : the odd primes dividing some  $x^2 - 2$  are the primes  $p \equiv \pm 1 \pmod 8$ , which carry only half of the usual weight in Mertens' theorem (with the character  $\chi_8$  and finite sums only). A finite set  $S$  of large primes  $q \equiv \pm 1 \pmod 8$  with  $\sum_{q \in S} 1/q \ge 1$ , and a finite sieve by the Chinese remainder theorem, push the proportion strictly above one half. All constants are explicit.

The complete argument, written step by step as a research article, is in [`docs/erdos-372.pdf`](docs/erdos-372.pdf) (LaTeX source: [`docs/erdos-372.tex`](docs/erdos-372.tex)). Each Lean file follows one section of the article.

**Blueprint.** The [blueprint](https://tristan-mrtn.github.io/erdos-372/) presents the proof statement by statement, with the Lean declarations of each statement, links to their source and the [dependency graph](https://tristan-mrtn.github.io/erdos-372/dep_graph_document.html). It also exists as a [PDF](https://tristan-mrtn.github.io/erdos-372/blueprint.pdf). Its source, and how to build it and add an entry, are in [`blueprint/`](blueprint).

## Layout

| Path | Content | Article |
|---|---|---|
| [`lean/Erdos372/Reduction.lean`](lean/Erdos372/Reduction.lean) | Peaks, triplet lemma, reduction to a density statement | § 3 |
| [`lean/Erdos372/Mertens.lean`](lean/Erdos372/Mertens.lean) | Mertens' first theorem, in elementary form | § 4.1 |
| [`lean/Erdos372/Character.lean`](lean/Erdos372/Character.lean) | The character $\chi_8$, summation by parts,  $L(N) \ge 1/3$  | § 4.2 |
| [`lean/Erdos372/MertensMod8.lean`](lean/Erdos372/MertensMod8.lean) | Mertens-type bounds for the primes $p \equiv \pm 1 \pmod 8$  | § 4.3, 4.4 |
| [`lean/Erdos372/Roots.lean`](lean/Erdos372/Roots.lean) | Roots of  $x^2 \equiv 2$ modulo prime powers, local bound | § 5 |
| [`lean/Erdos372/Sieve.lean`](lean/Erdos372/Sieve.lean) | Finite sieve by the Chinese remainder theorem | § 6 |
| [`lean/Erdos372/ChebyshevStep.lean`](lean/Erdos372/ChebyshevStep.lean) | Smooth part of  $x^2 - 2$  and the inequality  $(\star)$  | § 7 |
| [`lean/Erdos372/Blocks.lean`](lean/Erdos372/Blocks.lean) | Finite sets of primes  $q \equiv \pm 1 \pmod 8$  with  $\sum 1/q \ge 1$  | § 8 |
| [`lean/Erdos372/Density.lean`](lean/Erdos372/Density.lean) | The density statement and the main theorem | § 9 |
| [`lean/Verify.lean`](lean/Verify.lean) | `#print axioms` for the 45 finished theorems | |
| [`lean/audit/`](lean/audit) | Lean files of the independent audit | |
| [`blueprint/`](blueprint) | The blueprint: statements, Lean names and dependencies, for the web and PDF versions | |
| [`scripts/`](scripts) | `check_axioms.sh`, `replay_kernel.sh`, the audit scripts `audit*.sh`, the numerical checks `check_*.py`, and the blueprint scripts `build_blueprint.sh`, `blueprint_lean_links.py` and `check_blueprint_names.sh` | |
| [`docs/`](docs) | The article (LaTeX source, BibTeX references and PDF) | |
| [`AUDIT.md`](AUDIT.md) | Independent audit of the formalization (8 December 2026) | |

## How to verify

The Lean project lives in [`lean/`](lean). It pins Lean 4.33.1 ([`lean/lean-toolchain`](lean/lean-toolchain)), Mathlib `0df444a` and formal-conjectures `599cfdf` ([`lean/lake-manifest.json`](lean/lake-manifest.json)). With [elan](https://github.com/leanprover/elan) installed:

```sh
cd lean
lake exe cache get                 # download the compiled Mathlib
lake build                         # check the whole proof
bash ../scripts/check_axioms.sh    # fails on sorry or on a non-standard axiom
bash ../scripts/replay_kernel.sh   # replays every declaration in the Lean kernel (leanchecker)
```

`#print axioms` only reads the declarations as they were added to the environment; `replay_kernel.sh` checks them all again in the kernel, which also catches a declaration added without the kernel check.

Every statement was also tested numerically before it was formalized. The scripts need only Python 3:

```sh
for f in scripts/check_*.py; do python3 "$f" --quick; done   # drop --quick for the full ranges
```

The [CI](.github/workflows/verification.yml) runs the build, the axiom check, the kernel replay and the quick numerical checks on every push to `main` and on every pull request. A second workflow, [`blueprint.yml`](.github/workflows/blueprint.yml), builds the blueprint and checks that every Lean name it cites exists; on `main`, it publishes the blueprint on GitHub Pages.

To rebuild the article: `cd docs && latexmk -pdf erdos-372.tex`.

## Use of AI

This project was carried out with Claude models (Anthropic), under the direction of Tristan Martin.

- The proof in the family  $x^2 - 2$  was proposed by Claude Fable 5.2 (`claude-fable-5-2`, Anthropic API), in answers to prompts prepared by Tristan Martin; a second round of the same model critiqued it and proposed a formalization plan.
- The Lean formalization, the numerical checks, the article, the blueprint and this README were written by Claude Opus 5.5 (`claude-opus-5-5`, claude.ai and Claude Code). The same model, in Claude Code, ported the formalization for the Palomar registry and prepared the entry.
- The audit in [`AUDIT.md`](AUDIT.md), with the files of [`lean/audit/`](lean/audit) and the scripts `scripts/audit*.sh`, was carried out by Claude Sonnet 5.5 (`claude-sonnet-5-5`, Claude Code), a model that took no part in the proof or its formalization, run as a separate agent without access to the conversations that produced the proof. It is independent of those conversations, not of the vendor: the three models are Anthropic's.
- Nothing was accepted on a model's word: every statement was tested numerically, and the whole proof is checked by Lean. The statement itself comes from formal-conjectures and was written by humans.
- Each pull request states the model, the effort, the role of the AI and how the result was checked. The research log and the registry of every AI contribution, with the cost of the API calls, are kept in the git history, at commit [`db7db4e`](https://github.com/tristan-mrtn/erdos-372/tree/db7db4eff87921044de64aaa50af632ec2ce1e8e/docs).

## References

- P. Erdős and C. Pomerance, [*On the largest prime factors of n and n+1*](https://doi.org/10.1007/BF01818569), Aequationes Math. 17 (1978), 311–321.
- A. Balog, [*On triplets with descending largest prime factors*](https://doi.org/10.1556/sscmath.38.2001.1-4.3), Studia Sci. Math. Hungar. 38 (2001), 45–50.
- [Erdős problem #372](https://www.erdosproblems.com/372).
- The Formal Conjectures Authors, [*The Formal Conjectures Repository*](https://github.com/google-deepmind/formal-conjectures), 2025. The statement of `erdos_372` comes from this repository.
- M. Firsching, P. Lezeau, S. Mercuri, M. Z. Horváth, Y. Dillies, C. Sönne, E. Wieser, F. Zhang, T. Hubert, B. Agüera y Arcas and P. Kohli, [*Formal Conjectures: An Open and Evolving Benchmark for Verified Discovery in Mathematics*](https://arxiv.org/abs/2605.13171v1), 2026.
- [Mathlib](https://github.com/leanprover-community/mathlib4), the Lean mathematical library.

The references of the article, as BibTeX entries: [`docs/erdos-372.bib`](docs/erdos-372.bib).

## License

[Apache License 2.0](LICENSE).
