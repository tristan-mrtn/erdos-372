#!/usr/bin/env python3
"""Numerical check of Section 8 of the article: blocks of primes q ≡ ±1 (mod 8).

Tests, before formalization, the statements of `lean/Erdos372/Blocks.lean`. Notation: Λ = von
Mangoldt, χ = χ₈, F(d) = (1 + χ(d)) Λ(d)/d, block(N) = {q prime : N < q ≤ N², q ≡ ±1 (mod 8)}.

1. Mertens for Λ, lower bound: Σ_{d ≤ N} Λ(d)/d ≥ log N − 1 (N ≥ 1), from
   Σ_{d ≤ N} Λ(d) ⌊N/d⌋ = log N! and log N! ≥ N log N − N;
2. for a prime q ≠ 2: 1 + χ(q) = 2 if q ≡ ±1 (mod 8), 0 otherwise;
3. lower bound on a block: Σ_{N < d ≤ N²} F(d) ≥ log N − (13 log 4 + 65) (N ≥ 1), via
   Σ_{d ≤ N²} F ≥ 2 log N − 1 − 3 (2 + 2 (log 4 + 4)) and Σ_{d ≤ N} F ≤ log N + 7 log 4 + 34;
4. upper bound on a block (N ≥ 2), term by term and then for the sum:
   F(q) ≤ 4 log N · [q ≡ ±1 (mod 8)]/q for q prime, F(d) ≤ (2/N) Λ(d) for d not prime,
   Σ_{N < d ≤ N²} F ≤ 4 log N · Σ_{q ∈ block(N)} 1/q + 2 B, where B N bounds ψ(N²) − θ(N²)
   (here B = 3 (log 4 + 4), the constant of Mathlib's proof);
5. consequence: Σ_{q ∈ block(N)} 1/q ≥ 1/8 as soon as log N ≥ 2 (13 log 4 + 65 + 2B)
   (astronomical threshold, not testable; we print the minimal observed value of
   Σ_{block(N)} 1/q);
6. induction: successive disjoint blocks give a set S of primes ≡ ±1 (mod 8), all > K, with
   a sum Σ 1/q as large as wanted (illustration with K = 3).

Usage: python3 scripts/check_blocks.py [--quick]
  (N ≤ 1000, so d ≤ 10⁶, by default; N ≤ 100 with --quick)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4                   # ψ(x) ≤ (log 4 + 4) x (Mathlib)
B_CHI = 3 * (2 + 2 * C_PSI)        # Lemma 4.7: |Σ χ Λ/d| ≤ B_CHI
C_U = 7 * LOG4 + 34                # Lemma 4.9
C_0 = 13 * LOG4 + 65               # lower bound on a block
B_SQRT = 3 * C_PSI                 # ψ − θ ≤ B √x (constant of Mathlib's proof)
EPS = 1e-9


def chi(n):
    r = n % 8
    return 1 if r in (1, 7) else (-1 if r in (3, 5) else 0)


def sieve(n):
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if is_prime[p]:
            is_prime[p * p :: p] = bytearray(len(is_prime[p * p :: p]))
    return is_prime


def main():
    quick = "--quick" in sys.argv
    nmax = 100 if quick else 1000
    m = nmax * nmax
    is_prime = sieve(m)
    primes = [p for p in range(2, m + 1) if is_prime[p]]
    lam = [0.0] * (m + 1)
    for p in primes:
        lp = math.log(p)
        pk = p
        while pk <= m:
            lam[pk] = lp
            pk *= p

    # partial sums
    s_lam_div = [0.0] * (m + 1)      # Σ_{d ≤ x} Λ(d)/d
    s_f = [0.0] * (m + 1)            # Σ_{d ≤ x} (1 + χ(d)) Λ(d)/d
    s_chi = [0.0] * (m + 1)          # Σ_{d ≤ x} χ(d) Λ(d)/d
    s_np = [0.0] * (m + 1)           # Σ_{d ≤ x, d not prime} Λ(d) = ψ(x) − θ(x)
    s_f_np = [0.0] * (m + 1)         # Σ_{d ≤ x, d not prime} F(d)
    s_inv_q = [0.0] * (m + 1)        # Σ_{q ≤ x prime, q ≡ ±1 (8)} 1/q
    a = b = c = e = g = h = 0.0
    for d in range(1, m + 1):
        ld = lam[d]
        if ld:
            a += ld / d
            b += (1 + chi(d)) * ld / d
            c += chi(d) * ld / d
            if not is_prime[d]:
                e += ld
                g += (1 + chi(d)) * ld / d
        if is_prime[d] and d % 8 in (1, 7):
            h += 1 / d
        s_lam_div[d], s_f[d], s_chi[d], s_np[d], s_f_np[d], s_inv_q[d] = a, b, c, e, g, h

    # 1. Mertens for Λ, lower bound; identity Σ Λ(d) ⌊N/d⌋ = log N! (spot check)
    margin1 = min(s_lam_div[n] - (math.log(n) - 1) for n in range(1, m + 1))
    assert margin1 >= -EPS, margin1
    for n in list(range(1, 200)) + [10**3, 10**4]:
        if n > m:
            continue
        left = sum(lam[d] * (n // d) for d in range(1, n + 1))
        assert abs(left - math.lgamma(n + 1)) < 1e-6 * max(1, n), n
    print(f"1. Σ_{{d ≤ N}} Λ(d)/d ≥ log N − 1: {m} values of N as claimed, minimal margin {margin1:.3f}")

    # 2. 1 + χ(q) for a prime q ≠ 2
    for q in primes:
        if q != 2:
            assert 1 + chi(q) == (2 if q % 8 in (1, 7) else 0), q
    print(f"2. 1 + χ(q) ∈ {{0, 2}} according to q mod 8: {len(primes) - 1} odd primes as claimed")

    # 3. lower bound on a block, with the intermediate bounds
    margin3 = math.inf
    for n in range(1, nmax + 1):
        n2 = n * n
        assert abs(s_chi[n2]) <= B_CHI + EPS
        assert s_f[n2] >= 2 * math.log(n) - 1 - B_CHI - EPS
        assert s_f[n] <= math.log(n) + C_U + EPS
        block = s_f[n2] - s_f[n]
        assert block >= math.log(n) - C_0 - EPS, n
        margin3 = min(margin3, block - math.log(n))
    print(f"3. Σ_{{N < d ≤ N²}} F ≥ log N − {C_0:.1f}: N ≤ {nmax} as claimed "
          f"(empirically Σ ≥ log N {margin3:+.3f})")

    # 4. upper bound on a block, term by term and for the sum
    terms = 0
    for n in range(2, nmax + 1):
        n2 = n * n
        ln = math.log(n)
        for d in range(n + 1, n2 + 1):
            if not lam[d]:
                continue
            f = (1 + chi(d)) * lam[d] / d
            if is_prime[d]:
                bound = 4 * ln / d if d % 8 in (1, 7) else 0.0
            else:
                bound = 2 / n * lam[d]
            assert f <= bound + EPS, (n, d)
            terms += 1
        sum_q = s_inv_q[n2] - s_inv_q[n]
        np_block = s_f_np[n2] - s_f_np[n]
        assert np_block <= 2 / n * s_np[n2] + EPS, n
        assert s_np[n2] <= B_SQRT * n + EPS, n
        assert s_f[n2] - s_f[n] <= 4 * ln * sum_q + 2 * B_SQRT + EPS, n
    print(f"4. upper bounds term by term ({terms} pairs (N, d)) and for the sum: N ≤ {nmax} as claimed")

    # 5. threshold and observed values
    threshold = 2 * (C_0 + 2 * B_SQRT)
    minimum = min((s_inv_q[n * n] - s_inv_q[n], n) for n in range(3, nmax + 1))
    print(f"5. threshold of the proof: log N ≥ {threshold:.1f}; observed: Σ_{{block(N)}} 1/q ≥ "
          f"{minimum[0]:.3f} for 3 ≤ N ≤ {nmax} (minimum at N = {minimum[1]})")
    assert minimum[0] >= 1 / 8

    # 6. induction: successive disjoint blocks above K and max S
    k, target = 3, 0.5
    s, total, n = [], 0.0, 3
    while total < target:
        n = max(n, k, max(s, default=0))
        assert n * n <= m, "block too large for the illustration"
        block = [q for q in range(n + 1, n * n + 1) if is_prime[q] and q % 8 in (1, 7)]
        assert all(q > n >= x for q in block for x in s + [k])
        s += block
        total += sum(1 / q for q in block)
        n = n * n
    assert len(set(s)) == len(s) and all(q > k for q in s)
    print(f"6. induction (K = {k}): {len(s)} primes ≡ ±1 (mod 8), Σ 1/q = {total:.3f} ≥ {target}")
    print("OK")


if __name__ == "__main__":
    main()
