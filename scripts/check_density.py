#!/usr/bin/env python3
"""Numerical check of Section 9 of the article: assembly of DensityHypothesis.

Tests, before formalization, the ingredients of `lean/Erdos372/Density.lean`. Notation:
f(x) = x² − 2, A = A_X = {x ∈ [3, X] : P(f(x)) > X + 1}, sm_X the smooth part of Section 7, S a
set of primes q ≡ ±1 (mod 8), A' = {x ∈ A : some q ∈ S divides f(x)},
E = {x ∈ [3, X] : no q ∈ S divides f(x)} (the sieved set of Section 6).

1. certificate of the final contradiction (the one `linarith` must find): with
   a = |A|, a' = |A'|, e = |E|, L = log X, Σ = Σ_{x ∈ A} sm_X(x) and D = 12 C + 12, the sum
   of the inequalities
     (★)  X L − C X + Σ ≤ 2 L a,          Σ ≥ D a',          D (a − e) ≤ D a',
          (2L − D) a ≤ (2L − D) X/2,      D e ≤ D · 5X/12,
   left-hand side minus right-hand side, is exactly X (identity checked at random points):
   they are therefore incompatible with X > 0;
2. exp(−2) ≤ 1/3, hence |E| ≤ X exp(−2 Σ 1/q) + Q ≤ X/3 + X/12 as soon as Σ 1/q ≥ 1 and X ≥ 12Q;
3. on real data (X ≤ 3000, S = primes q ≡ ±1 (mod 8) of ]K, M]): A ⊆ A' ∪ E, and
   sm_X(x) ≥ log q ≥ log K for x ∈ A' and q ∈ S dividing f(x) (if X ≥ M);
4. DensityHypothesis observed: 2 |A_X| > X for every X tested beyond a small threshold (the
   parameters of the proof, D ≈ 1230 and X ≥ e^{D/2}, are out of reach of computation).

Usage: python3 scripts/check_density.py [--quick]   (X ≤ 3000 by default, X ≤ 600 with --quick)
"""

import math
import random
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4
C_SM = 1 + (7 * LOG4 + 34) + 4 * C_PSI + 2 * 3 * C_PSI   # constant of sum_sm_le (Section 7)
C_STAR = C_SM + 3                                         # constant of star_inequality (Section 7)


def sieve(n):
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if is_prime[p]:
            is_prime[p * p :: p] = bytearray(len(is_prime[p * p :: p]))
    return is_prime


def prime_factors(n, primes):
    res = []
    for p in primes:
        if p * p > n:
            break
        if n % p == 0:
            res.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        res.append(n)
    return res


def main():
    quick = "--quick" in sys.argv
    xmax = 600 if quick else 3000

    # 1. linear certificate
    rng = random.Random(372)
    for _ in range(1000):
        X, L, C, Sg, a, a2, e = (rng.uniform(-50, 50) for _ in range(7))
        D = 12 * C + 12
        terms = [
            (X * L - C * X + Sg) - 2 * L * a,
            D * a2 - Sg,
            D * (a - e) - D * a2,
            (2 * L - D) * a - (2 * L - D) * (X / 2),
            D * e - D * (5 * X / 12),
        ]
        assert abs(sum(terms) - X) < 1e-7 * (1 + abs(X) + abs(C * X) + abs(D * e)), terms
    print("1. certificate: the sum of the five inequalities is X (1000 random points)")

    # 2. exp(−2) ≤ 1/3 and 1/3 + 1/12 = 5/12
    assert math.exp(-2) <= 1 / 3 and 3 <= 2 + 1 <= math.exp(2)
    print(f"2. exp(−2) = {math.exp(-2):.4f} ≤ 1/3; |E| ≤ X/3 + X/12 = 5X/12 if X ≥ 12Q")

    # 3. real data
    is_prime = sieve(xmax + 2)
    primes = [p for p in range(2, xmax + 1) if is_prime[p]]
    pmax = {x: max(prime_factors(x * x - 2, primes)) for x in range(3, xmax + 1)}
    tests = 0
    for k, m in ((10, 60), (40, 300), (100, 600)):
        s = [q for q in range(k + 1, m + 1) if is_prime[q] and q % 8 in (1, 7)]
        div_s = {x: [q for q in s if (x * x - 2) % q == 0] for x in range(3, xmax + 1)}
        for X in range(max(m, 3), xmax + 1, 25):
            for x in range(3, X + 1):
                if pmax[x] <= X + 1:
                    continue                      # x ∉ A
                if not div_s[x]:
                    continue                      # x ∈ E (no q ∈ S divides f(x))
                # x ∈ A': sm_X(x) = log f − log P(f), since P(f)² > X² ≥ f (exponent 1)
                sm = math.log(x * x - 2) - math.log(pmax[x])
                for q in div_s[x]:
                    assert q <= X + 1 and sm >= math.log(q) - 1e-9 and q > k
                tests += 1
    print(f"3. A ⊆ A' ∪ E and sm_X(x) ≥ log q > log K on A': {tests} pairs (X, x) as claimed")

    # 4. DensityHypothesis observed
    threshold = None
    for X in range(3, xmax + 1):
        a = sum(1 for x in range(3, X + 1) if pmax[x] > X + 1)
        if 2 * a <= X:
            threshold = X
    d = 12 * C_STAR + 12
    print(f"4. 2|A_X| > X for every X from {(threshold or 2) + 1} to {xmax}; parameters of the proof: "
          f"C = {C_STAR:.1f}, D = {d:.0f}, X ≥ e^{{D/2}} ≈ 10^{d / 2 / math.log(10):.0f}")
    print("OK")


if __name__ == "__main__":
    main()
