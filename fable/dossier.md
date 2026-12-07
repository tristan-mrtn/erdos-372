# Research dossier: an elementary proof for Erdős problem #372

You are helping with a research project. Read the whole dossier, then work on the specific angle given at the end of the message.

## The problem

Let P(n) denote the largest prime factor of n, with P(1) = 1. Prove that there are infinitely many n with

    P(n) > P(n+1) > P(n+2).

## What is known

- **Erdős and Pomerance (1978)**, *On the largest prime factors of n and n+1*, Aequationes Math. 17. They showed that the three other patterns of (P(n), P(n+1), P(n+2)) occur infinitely often, with elementary arguments. For the increasing pattern they take n + 1 = p^(2^m) with p prime and m the least k such that P(p^(2^k) + 1) > p. They could not do the decreasing pattern and wrote that perhaps they were overlooking a simple proof.
- **Balog (2001)** proved the decreasing pattern, with at least c·√x solutions up to x, using sieve methods; his solutions have the form n = m² − 2, i.e. (n, n+1, n+2) = (m² − 2, m² − 1, m²) (as stated by Tao and Teräväinen, 2019).
- **Kim (2020)**, *Two remarks on the largest prime factors of n and n+1*, J. Integer Sequences 23: a half-page proof using the Maynard–Tao theorem (at least two primes among the values of an admissible set of linear forms). We have formalized Kim's argument in Lean 4 / Mathlib, conditionally on that theorem.
- **Tao and Teräväinen (2019)**, *Value patterns of multiplicative functions and related sequences*, arXiv:1904.05096: related results on patterns of P.

Every known proof uses sieve methods or deep results on primes. **The goal is an elementary proof**: no sieve, no Bombieri–Vinogradov, no Maynard–Tao. Acceptable tools include elementary number theory, Chebyshev-type bounds, Bertrand's postulate, the Sylvester–Schur theorem, Zsigmondy / Bang (primitive prime divisors), cyclotomic polynomials, Pell equations, Størmer's theorem (finitely many pairs of consecutive S-smooth integers), Dirichlet's theorem on primes in arithmetic progressions. The ideal proof could later be formalized in Lean / Mathlib, so simpler is better.

## A useful identity (Kim's construction, relaxed)

For all integers u, d, K, r ≥ 1, put

    A = d(u+1)(u+2)K·r + 1,   B = d·u(u+2)K·r + 1,   T = d·u(u+1)K·r + 1,   n = u·A.

Then n + 1 = (u+1)·B and n + 2 = (u+2)·T, so

    P(n) = max(P(u), P(A)),  P(n+1) = max(P(u+1), P(B)),  P(n+2) = max(P(u+2), P(T)),

and A > B > T. For u = d = K = 1 this is just n = 6r + 1, n + 1 = 2(3r + 1), n + 2 = 3(2r + 1): among n ≡ 1 (mod 6), the problem is to find infinitely many r with P(6r + 1) > P(3r + 1) > P(2r + 1). Kim makes A and B both prime (then P(T) ≤ T < B), which needs two simultaneous primes. Note that A < 2B when u ≥ 1, so P(A) > B forces A itself to be prime: Dirichlet's theorem alone (B prime) is not enough in this exact construction.

## Numerical data (computed by us, script `scripts/explore_familles.py`)

- Among 2 ≤ n ≤ 2·10^6, the pattern P(n) > P(n+1) > P(n+2) holds for 16.4 % of n (the four sign patterns have frequencies 0.164, 0.336, 0.336, 0.164).
- In the family (m² − 1, m², m² + 1) (not Balog's), m ≤ 10^5: the pattern holds for 1.6 % of m.
- In the families (p^K − 2, p^K − 1, p^K) the pattern holds iff P(p^K − 2) > P(p^K − 1) > p. For K ≤ 45 it holds for:
  - p = 2: K = 4, 6, 8, 10, 12, 14, 18, 20, 24, 28, 30, 32, 34, 35, 36, 38, 39, 40, 42, 44;
  - p = 3: all K in [4, 45] except 7, 11, 13, 26, 29, 43;
  - p = 5: all K in [3, 45] except 11, 13, 29, 31, 43;
  - p = 7: 33 of the 44 values K = 2, …, 45 (exceptions 2, 4, 13, 18, 19, 23, 32, 34, 37, 41, 43).

  For p = 2 this is P(2^(K−1) − 1) > P(2^K − 1). Proving it for infinitely many K seems to need lower bounds for P(2^m − 1) far stronger than what is known (Stewart's bound is only slightly better than m, while the cyclotomic factors have size about 2^φ(m)).

## Obstacles we already know (do not just repeat them)

- Making n + 2 (or T) very smooth is easy (perfect powers, cyclotomic factorizations). The hard part is to force P(n) > P(n+1) with both large and correctly ordered, without knowing primality or strong lower bounds on largest prime factors.
- Known elementary lower bounds for P(f(m)) along polynomial or exponential sequences are weak (of logarithmic or slightly superlinear size), far below the sizes that need to be compared.

## What we expect from your answer

Answer in English, with these sections:

1. **Idea**: the strategy in a few lines.
2. **Proof, or precise gap**: a complete, rigorous argument; if you cannot complete it, state exactly the missing lemma and why it is plausible or hard.
3. **External results used**: each with its standard name and the exact statement you use. Do not invent references.
4. **Weakest step and confidence**: which step is most likely to be wrong, and your confidence (0 to 100 %) that the whole argument is correct.
5. **Numerical checks**: concrete computations we can run to test your claims.

Partial progress stated honestly is more useful than an overstated proof.
