#!/usr/bin/env python3
"""Numerical check of Section 5 of the article: roots of x² ≡ 2 modulo p^j.

Tests, before formalization, the statements of `lean/Erdos372/Roots.lean`, with
N_X(d) = #{x ∈ [3, X] : d ∣ x² − 2}, χ = χ₈ and Λ the von Mangoldt function:

1. for x ≥ 2: 4 ∤ x² − 2, and x² − 2 is even if and only if x is even;
2. every odd prime p that divides x² − 2 satisfies p ≡ ±1 (mod 8), hence χ(p) = 1
   (complete test modulo p for p ≤ M, and by factorization for x ≤ X_max);
3. if p is an odd prime and p^j divides x² − 2 and y² − 2, then x ≡ y or x ≡ −y
   (mod p^j): the roots of r² ≡ 2 in [0, p^j) are at most two, opposite to each other
   (complete test for p^j ≤ M);
4. N_X(d) ≤ 2 (⌊X/d⌋ + 1) for every prime power d, with N_X(2) ≤ ⌊X/2⌋ + 1 and
   N_X(2^j) = 0 for j ≥ 2; in particular N_X(d) ≤ 2 if d > X;
5. local bound: Λ(d) N_X(d) ≤ (1 + χ(d)) Λ(d) (X/d + 1) for every d ≥ 1;
6. if q ≡ ±1 (mod 8) is prime, r² ≡ 2 (mod q) has exactly two solutions in [0, q),
   so at most q − 2 residues are not roots (used by the sieve, Section 6).

Statements 4 and 5 are tested for every X ≤ X_max and every prime power d (only the values
of d that divide some x² − 2 with x ≤ X can break the inequality, and the right-hand side
increases with X: it is enough to test d when N_X(d) increases).

Usage: python3 scripts/check_roots.py [--quick]
  (X_max = 10⁴ and M = 2·10⁴ by default; X_max = 2000 and M = 4000 with --quick, for the CI)
"""

import math
import sys


def chi(n):
    r = n % 8
    if r in (1, 7):
        return 1
    if r in (3, 5):
        return -1
    return 0


def primes_up_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(sieve[p * p :: p]))
    return [p for p in range(n + 1) if sieve[p]]


def factorize(n, primes):
    """List of the (p, v_p(n)); `primes` must contain every prime ≤ √n."""
    res = []
    for p in primes:
        if p * p > n:
            break
        if n % p == 0:
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            res.append((p, v))
    if n > 1:
        res.append((n, 1))
    return res


def roots_mod(m):
    return [r for r in range(m) if (r * r - 2) % m == 0]


def main():
    quick = "--quick" in sys.argv
    xmax = 2000 if quick else 10**4
    M = 4000 if quick else 2 * 10**4
    primes = primes_up_to(max(xmax, M))

    # 1. 4 ∤ x² − 2; parity.
    for x in range(2, xmax + 1):
        f = x * x - 2
        assert f % 4 != 0, x
        assert (f % 2 == 0) == (x % 2 == 0), x
    print(f"1. 4 ∤ x² − 2 and parity: as claimed for 2 ≤ x ≤ {xmax}")

    # 2, 3, 6: complete tests modulo p^j.
    n_mod, n_q = 0, 0
    for p in primes:
        if p == 2 or p > M:
            continue
        m = p
        while m <= M:
            roots = roots_mod(m)
            if chi(p) != 1:
                # 2. no root modulo p (hence modulo p^j) if p ≡ ±3 (mod 8)
                assert not roots, (p, m)
            # 3. at most two roots, opposite to each other
            assert len(roots) <= 2, (m, roots)
            if len(roots) == 2:
                assert (roots[0] + roots[1]) % m == 0, (m, roots)
            if m == p and chi(p) == 1:
                # 6. exactly two roots modulo q ≡ ±1 (mod 8)
                assert len(roots) == 2, (p, roots)
                n_q += 1
            n_mod += 1
            m *= p
    print(f"2, 3. roots modulo p^j (p odd, p^j ≤ {M}): {n_mod} moduli as claimed")
    print(f"6. two roots modulo q ≡ ±1 (mod 8): {n_q} primes q ≤ {M} as claimed")

    # 4, 5: counts N_X(d) for every X ≤ xmax.
    N = {}            # N[d] = N_X(d) for the current X, d a prime power
    base = {}         # base[d] = p
    n_tests, min_margin = 0, math.inf
    for X in range(3, xmax + 1):
        x = X        # we add x = X to [3, X − 1]
        for p, v in factorize(x * x - 2, primes):
            # 2. by factorization
            assert p == 2 or chi(p) == 1, (x, p)
            if p == 2:
                assert v == 1, x
            d = 1
            for _ in range(v):
                d *= p
                N[d] = N.get(d, 0) + 1
                base[d] = p
                n = N[d]
                # 4. N_X(d) ≤ 2 (⌊X/d⌋ + 1); N_X(2) ≤ ⌊X/2⌋ + 1
                assert n <= 2 * (X // d + 1), (X, d, n)
                if d == 2:
                    assert n <= X // 2 + 1, (X, n)
                if d > X:
                    assert n <= 2, (X, d, n)
                # 5. Λ(d) N_X(d) ≤ (1 + χ(d)) Λ(d) (X/d + 1)
                lam = math.log(p)
                left = lam * n
                right = (1 + chi(d)) * lam * (X / d + 1)
                assert left <= right + 1e-9, (X, d, n)
                min_margin = min(min_margin, right - left)
                n_tests += 1
    assert all(d % 4 != 0 for d in N), "N_X(2^j) = 0 for j ≥ 2"
    print(f"4, 5. counts and local bound: {n_tests} tests as claimed "
          f"(X ≤ {xmax}, {len(N)} prime powers d), minimal margin {min_margin:.3f}")
    print("OK")


if __name__ == "__main__":
    main()
