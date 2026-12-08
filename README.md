# Erdős problem #372 in Lean

[![Verification](https://github.com/tristan-mrtn/erdos-372/actions/workflows/verification.yml/badge.svg)](https://github.com/tristan-mrtn/erdos-372/actions/workflows/verification.yml)

A complete Lean 4 formalization of an elementary proof that there are infinitely many integers $n$ with

$$P(n) > P(n+1) > P(n+2),$$

where $P(n)$ is the largest prime factor of $n$. Erdős and Pomerance asked this question in 1978 ([Erdős problem #372](https://www.erdosproblems.com/372)); Balog answered it in 2001 with sieve methods. The proof formalized here only uses Chebyshev-type and Mertens-type estimates, the supplementary law of quadratic reciprocity for 2 and the Chinese remainder theorem.

## Main theorem

```lean
theorem Erdos372Project.erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite

theorem Erdos372Project.erdos_372_official : type_of% Erdos372.erdos_372
```

The statement is the one of [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) (`FormalConjectures/ErdosProblems/372.lean`), where the problem is stated but left as `sorry`. The second theorem checks with `type_of%` that our statement has exactly its type; only the type is used. Both theorems, and the 43 other finished theorems listed in [`lean/Verify.lean`](lean/Verify.lean), depend only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`.

**Status.** The formal proof is complete and checked by the CI on every change. The mathematical argument has not yet been reviewed by a human expert.

## The proof in short

Take $n = x^2 - 2$, so that $n + 1 = (x-1)(x+1)$ and $n + 2 = x^2$. Call $x$ a *peak* if $P(x)$ is larger than both $P(x-1)$ and $P(x+1)$. If $x \ge 3$ is not a peak and $x^2 - 2$ has a prime factor larger than $x + 1$, then $n = x^2 - 2$ is a solution. Two peaks are never adjacent, so it is enough that, for all large $X$, more than half of the integers $x \in [3, X]$ have a prime factor of $x^2 - 2$ larger than $X + 1$.

This density statement comes from Chebyshev's argument on $\prod_{x \le X} (x^2 - 2)$: the odd primes dividing some $x^2 - 2$ are the primes $p \equiv \pm 1 \pmod 8$, which carry only half of the usual weight in Mertens' theorem (with the character $\chi_8$ and finite sums only). A finite set $S$ of large primes $q \equiv \pm 1 \pmod 8$ with $\sum_{q \in S} 1/q \ge 1$, and a finite sieve by the Chinese remainder theorem, push the proportion strictly above one half. All constants are explicit.

The complete argument, written step by step as a research article, is in [`docs/erdos-372.pdf`](docs/erdos-372.pdf) (LaTeX source: [`docs/erdos-372.tex`](docs/erdos-372.tex)). Each Lean file follows one section of the article.

## Layout

| Path | Content | Article |
|---|---|---|
| [`lean/Erdos372/Reduction.lean`](lean/Erdos372/Reduction.lean) | Peaks, triplet lemma, reduction to a density statement | § 3 |
| [`lean/Erdos372/Mertens.lean`](lean/Erdos372/Mertens.lean) | Mertens' first theorem, in elementary form | § 4.1 |
| [`lean/Erdos372/Character.lean`](lean/Erdos372/Character.lean) | The character $\chi_8$, summation by parts, $L(N) \ge 1/3$ | § 4.2 |
| [`lean/Erdos372/MertensMod8.lean`](lean/Erdos372/MertensMod8.lean) | Mertens-type bounds for the primes $p \equiv \pm 1 \pmod 8$ | § 4.3, 4.4 |
| [`lean/Erdos372/Roots.lean`](lean/Erdos372/Roots.lean) | Roots of $x^2 \equiv 2$ modulo prime powers, local bound | § 5 |
| [`lean/Erdos372/Sieve.lean`](lean/Erdos372/Sieve.lean) | Finite sieve by the Chinese remainder theorem | § 6 |
| [`lean/Erdos372/ChebyshevStep.lean`](lean/Erdos372/ChebyshevStep.lean) | Smooth part of $x^2 - 2$ and the inequality $(\star)$ | § 7 |
| [`lean/Erdos372/Blocks.lean`](lean/Erdos372/Blocks.lean) | Finite sets of primes $q \equiv \pm 1 \pmod 8$ with $\sum 1/q \ge 1$ | § 8 |
| [`lean/Erdos372/Density.lean`](lean/Erdos372/Density.lean) | The density statement and the main theorem | § 9 |
| [`lean/Verify.lean`](lean/Verify.lean) | `#print axioms` for the 45 finished theorems | |
| [`scripts/`](scripts) | `check_axioms.sh` and the numerical checks `check_*.py` | |
| [`docs/`](docs) | The article (LaTeX and PDF) | |

## How to verify

The Lean project lives in [`lean/`](lean). It pins Lean 4.33.1 ([`lean/lean-toolchain`](lean/lean-toolchain)), Mathlib `0df444a` and formal-conjectures `599cfdf` ([`lean/lake-manifest.json`](lean/lake-manifest.json)). With [elan](https://github.com/leanprover/elan) installed:

```sh
cd lean
lake exe cache get                 # download the compiled Mathlib
lake build                         # check the whole proof
bash ../scripts/check_axioms.sh    # fails on sorry or on a non-standard axiom
```

Every statement was also tested numerically before it was formalized. The scripts need only Python 3:

```sh
for f in scripts/check_*.py; do python3 "$f" --quick; done   # drop --quick for the full ranges
```

The [CI](.github/workflows/verification.yml) runs the build, the axiom check and the quick numerical checks on every push to `main` and on every pull request.

To rebuild the article: `cd docs && latexmk -pdf erdos-372.tex`.

## Use of AI

This project was carried out with Claude models (Anthropic), under the direction of Tristan Martin.

- The proof in the family $x^2 - 2$ was proposed by Claude Fable 5.2 (`claude-fable-5-2`, Anthropic API), in answers to prompts prepared by Tristan Martin; a second round of the same model critiqued it and proposed a formalization plan.
- The Lean formalization, the numerical checks, the article and this README were written by Claude Opus 5.5 (`claude-opus-5-5`, claude.ai).
- Nothing was accepted on a model's word: every statement was tested numerically, and the whole proof is checked by Lean. The statement itself comes from formal-conjectures and was written by humans.
- Each pull request states the model, the effort, the role of the AI and how the result was checked. The research log and the registry of every AI contribution, with the cost of the API calls, are kept in the git history, at commit [`db7db4e`](https://github.com/tristan-mrtn/erdos-372/tree/db7db4eff87921044de64aaa50af632ec2ce1e8e/docs).

## References

- P. Erdős and C. Pomerance, *On the largest prime factors of n and n+1*, Aequationes Math. 17 (1978), 311–321.
- A. Balog, *On triplets with descending largest prime factors*, Studia Sci. Math. Hungar. 38 (2001), 45–50.
- [Erdős problem #372](https://www.erdosproblems.com/372).
- The Formal Conjectures Authors, [*The Formal Conjectures Repository*](https://github.com/google-deepmind/formal-conjectures), 2025, and M. Firsching, P. Lezeau, S. Mercuri, M. Z. Horváth, Y. Dillies, C. Sönne, E. Wieser, F. Zhang, T. Hubert, B. Agüera y Arcas and P. Kohli, [*Formal Conjectures: An Open and Evolving Benchmark for Verified Discovery in Mathematics*](https://arxiv.org/abs/2605.13171v1), 2026. The statement of `erdos_372` comes from this repository; please cite it as its authors ask:

  ```bibtex
  @misc{FormalConjectures,
    author       = {{The Formal Conjectures Authors}},
    title        = {{T}he {F}ormal {C}onjectures {R}epository},
    year         = {2025},
    url          = {https://github.com/google-deepmind/formal-conjectures},
  }

  @article{FormalConjecturesPaper,
    author = {Firsching, Moritz and Lezeau, Paul and Mercuri, Salvatore
      and Horv{\'a}th, Mikl{\'o}s Z and Dillies, Ya{\"e}l and S{\"o}nne, Calle and Wieser, Eric and
      Zhang, Fred and Hubert, Thomas and Ag{\"u}era y Arcas, Blaise and Kohli, Pushmeet},
    title = {{F}ormal {C}onjectures: {A}n {O}pen and {E}volving {B}enchmark for {V}erified {D}iscovery in {M}athematics},
    year = {2026},
    url = {https://arxiv.org/abs/2605.13171v1},
  }
  ```

- [Mathlib](https://github.com/leanprover-community/mathlib4), the Lean mathematical library.

## License

[Apache License 2.0](LICENSE).
