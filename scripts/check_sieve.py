#!/usr/bin/env python3
"""Numerical check of Section 6 of the article: finite sieve by the Chinese remainder theorem.

Tests, before formalization, the statements of `lean/Erdos372/Sieve.lean`. For a finite set S
of primes q ≡ ±1 (mod 8), with Q = ∏_{q ∈ S} q:

1. good residues: #{r ∈ [0, Q) : r² ≢ 2 (mod q) for every q ∈ S} ≤ ∏_{q ∈ S} (q − 2)
   (equality expected: two roots modulo each q, Chinese remainder theorem);
2. sieve: #{x ∈ [3, X] : no q ∈ S divides x² − 2} ≤ (⌊X/Q⌋ + 1) ∏ (q − 2);
3. real version: (⌊X/Q⌋ + 1) ∏ (q − 2) ≤ X ∏ (1 − 2/q) + Q;
4. ∏ (1 − 2/q) ≤ exp(−2 Σ 1/q).

The sets S tested: all subsets of at most 3 elements of the primes q ≡ ±1 (mod 8) up to 100
with Q ≤ 3·10⁴ (at most 2 elements, q ≤ 50 and Q ≤ 2·10⁴ with --quick), and every X from 3
to 4Q.

Usage: python3 scripts/check_sieve.py [--quick]
"""

import itertools
import math
import sys


def primes_q(n):
    """Primes q ≤ n with q ≡ ±1 (mod 8)."""
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(sieve[p * p :: p]))
    return [p for p in range(n + 1) if sieve[p] and p % 8 in (1, 7)]


def good_residues(S, Q):
    return [r for r in range(Q) if all((r * r - 2) % q != 0 for q in S)]


def sieve_counts(S, Xmax):
    """c[X] = #{x ∈ [3, X] : no q ∈ S divides x² − 2}, for 0 ≤ X ≤ Xmax."""
    is_root = {q: [(r * r - 2) % q == 0 for r in range(q)] for q in S}
    c = [0] * (Xmax + 1)
    for x in range(1, Xmax + 1):
        good = x >= 3 and not any(is_root[q][x % q] for q in S)
        c[x] = c[x - 1] + good
    return c


def main():
    quick = "--quick" in sys.argv
    qmax = 50 if quick else 100
    max_size = 2 if quick else 3
    Qmax = 2 * 10**4 if quick else 3 * 10**4
    qs = primes_q(qmax)
    sets = []
    for k in range(0, max_size + 1):
        for S in itertools.combinations(qs, k):
            if math.prod(S) <= Qmax:
                sets.append(S)
    # a longer set of primes q ≡ ±1 (mod 8)
    sets.append(tuple(qs[:3]))

    n_tests, min_margin = 0, math.inf
    for S in sets:
        Q = math.prod(S)
        P2 = math.prod(q - 2 for q in S)
        good = good_residues(S, Q)
        assert len(good) <= P2, (S, len(good), P2)       # 1.
        assert len(good) == P2, (S, len(good), P2)       # equality (not used)
        real_prod = math.prod(1 - 2 / q for q in S)
        assert real_prod <= math.exp(-2 * sum(1 / q for q in S)) + 1e-15, S   # 4.
        c = sieve_counts(S, 4 * Q + 3)
        for X in range(3, 4 * Q + 4):
            n = c[X]
            nat_bound = (X // Q + 1) * P2
            assert n <= nat_bound, (S, X, n, nat_bound)                   # 2.
            real_bound = X * real_prod + Q
            assert nat_bound <= real_bound + 1e-9, (S, X, nat_bound, real_bound)   # 3.
            min_margin = min(min_margin, nat_bound - n)
            n_tests += 1
    print(f"1, 4. good residues = ∏ (q − 2) and ∏ (1 − 2/q) ≤ exp(−2 Σ 1/q): "
          f"{len(sets)} sets S as claimed (q ≤ {qmax}, Q ≤ {Qmax})")
    print(f"2, 3. sieve and real version: {n_tests} pairs (S, X) as claimed, "
          f"minimal margin {min_margin}")
    print("OK")


if __name__ == "__main__":
    main()
