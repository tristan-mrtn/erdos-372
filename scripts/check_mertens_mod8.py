#!/usr/bin/env python3
"""Numerical check of Sections 4.3 and 4.4 of the article: Mertens for the primes ≡ ±1 (mod 8).

Tests, before formalization, the statements of `lean/Erdos372/MertensMod8.lean`
(χ = χ₈, Λ = von Mangoldt function, L(M) = Σ_{m ≤ M} χ(m)/m):

1. convolution identity: Σ_{n ≤ N} χ(n) log n / n = Σ_{d ≤ N} χ(d) Λ(d)/d · L(⌊N/d⌋);
2. |L(⌊N/d⌋) − L(N)| ≤ 2d/N for 1 ≤ d ≤ N;
3. ψ(N) = Σ_{d ≤ N} Λ(d) ≤ (log 4 + 4) N (Mathlib's bound);
4. Lemma 4.7: |Σ_{d ≤ N} χ(d) Λ(d)/d| ≤ 3 (2 + 2 (log 4 + 4));
5. Mertens for Λ: Σ_{d ≤ N} Λ(d)/d ≤ log N + log 4 + 4;
6. Lemma 4.9: Σ_{d ≤ N} (1 + χ(d)) Λ(d)/d ≤ log N + 7 log 4 + 34, and the same bound for the
   sum over the primes only, Σ_{p ≤ N} (1 + χ(p)) log p / p.

Also prints the values reached, to measure the margin of the (non-optimized) constants.

Usage: python3 scripts/check_mertens_mod8.py [--quick]
  (N ≤ 10⁶ by default, N ≤ 10⁵ with --quick, used by the CI)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4                    # ψ(N) ≤ C_PSI · N
C_LEMMA5 = 3 * (2 + 2 * C_PSI)      # |Σ χ Λ / d| ≤ C_LEMMA5
C_LAMBDA = LOG4 + 4                 # Σ Λ / d ≤ log N + C_LAMBDA
C_LEMMA6 = 7 * LOG4 + 34            # Σ (1 + χ) Λ / d ≤ log N + C_LEMMA6
assert abs(C_LAMBDA + C_LEMMA5 - C_LEMMA6) < 1e-12


def chi(n):
    r = n % 8
    if r in (1, 7):
        return 1
    if r in (3, 5):
        return -1
    return 0


def von_mangoldt(nmax):
    """Λ(n) for n ≤ nmax, and which n are prime (sieve of the smallest prime factor)."""
    spf = list(range(nmax + 1))
    for p in range(2, math.isqrt(nmax) + 1):
        if spf[p] == p:
            for m in range(p * p, nmax + 1, p):
                if spf[m] == m:
                    spf[m] = p
    lam = [0.0] * (nmax + 1)
    is_prime = [False] * (nmax + 1)
    for n in range(2, nmax + 1):
        p = spf[n]
        is_prime[n] = p == n
        m = n
        while m % p == 0:
            m //= p
        if m == 1:
            lam[n] = math.log(p)
    return lam, is_prime


def main():
    nmax = 10**5 if "--quick" in sys.argv else 10**6
    lam, is_prime = von_mangoldt(nmax)

    # Partial sums, indexed by N (value 0 at N = 0).
    L = [0.0] * (nmax + 1)      # Σ_{m ≤ N} χ(m)/m
    T = [0.0] * (nmax + 1)      # Σ_{n ≤ N} χ(n) log n / n
    S = [0.0] * (nmax + 1)      # Σ_{d ≤ N} χ(d) Λ(d)/d
    A = [0.0] * (nmax + 1)      # Σ_{d ≤ N} Λ(d)/d
    psi = [0.0] * (nmax + 1)    # Σ_{d ≤ N} Λ(d)
    U = [0.0] * (nmax + 1)      # Σ_{d ≤ N} (1 + χ(d)) Λ(d)/d
    P = [0.0] * (nmax + 1)      # Σ_{p ≤ N} (1 + χ(p)) log p / p
    for n in range(1, nmax + 1):
        c = chi(n)
        L[n] = L[n - 1] + c / n
        T[n] = T[n - 1] + c * math.log(n) / n
        S[n] = S[n - 1] + c * lam[n] / n
        A[n] = A[n - 1] + lam[n] / n
        psi[n] = psi[n - 1] + lam[n]
        U[n] = U[n - 1] + (1 + c) * lam[n] / n
        P[n] = P[n - 1] + ((1 + c) * math.log(n) / n if is_prime[n] else 0.0)

    # 1. Convolution identity (Lemma 4.6), on a sample of N.
    sample = sorted(set(range(1, 301)) | {1000, 4096, 10007, 65536, nmax})
    max_gap = 0.0
    for N in sample:
        right = sum(chi(d) * lam[d] / d * L[N // d] for d in range(1, N + 1))
        gap = abs(T[N] - right)
        assert gap <= 1e-8 * max(1.0, abs(T[N])), (N, T[N], right)
        max_gap = max(max_gap, gap)
    print(f"1. convolution identity: checked for {len(sample)} values of N "
          f"(maximal gap {max_gap:.1e})")

    # 2. |L(⌊N/d⌋) − L(N)| ≤ 2d/N, for every d ≤ N, on a sample of N.
    max_ratio = 0.0
    for N in sorted(set(range(1, 2001)) | {10007, nmax}):
        for d in range(1, N + 1):
            gap = abs(L[N // d] - L[N])
            assert gap <= 2 * d / N + 1e-12, (N, d)
            max_ratio = max(max_ratio, gap / (2 * d / N))
    print(f"2. |L(N/d) − L(N)| ≤ 2d/N: checked (maximal ratio to the bound {max_ratio:.3f})")

    # 3. to 6.: for every N ≤ nmax.
    def maximum(f):
        """(max of f(N) for 1 ≤ N ≤ nmax, an N where it is reached)."""
        return max((f(N), N) for N in range(1, nmax + 1))

    r_psi, n_psi = maximum(lambda N: psi[N] / N)
    assert r_psi <= C_PSI
    s_max, n_s = maximum(lambda N: abs(S[N]))
    assert s_max <= C_LEMMA5
    a_max, n_a = maximum(lambda N: A[N] - math.log(N))
    assert a_max <= C_LAMBDA
    u_max, n_u = maximum(lambda N: U[N] - math.log(N))
    assert u_max <= C_LEMMA6
    p_max, n_p = maximum(lambda N: P[N] - math.log(N))
    assert p_max <= C_LEMMA6
    assert all(P[N] <= U[N] + 1e-12 for N in range(1, nmax + 1))
    print(f"3. max ψ(N)/N = {r_psi:.4f}, at N = {n_psi} (bound log 4 + 4 = {C_PSI:.4f})")
    print(f"4. max |Σ χ(d)Λ(d)/d| = {s_max:.4f}, at N = {n_s} (bound of Lemma 4.7: "
          f"{C_LEMMA5:.2f}); value at N = {nmax}: {S[nmax]:.4f}")
    print(f"5. max (Σ Λ(d)/d − log N) = {a_max:.4f}, at N = {n_a} (bound log 4 + 4 = "
          f"{C_LAMBDA:.4f}); value at N = {nmax}: {A[nmax] - math.log(nmax):.4f}")
    print(f"6. max (Σ (1 + χ(d))Λ(d)/d − log N) = {u_max:.4f}, at N = {n_u}; over the primes "
          f"only: {p_max:.4f}, at N = {n_p} (bound of Lemma 4.9: {C_LEMMA6:.2f}); "
          f"values at N = {nmax}: {U[nmax] - math.log(nmax):.4f} and "
          f"{P[nmax] - math.log(nmax):.4f}")
    print(f"OK: statements of Sections 4.3 and 4.4 checked for N ≤ {nmax}")


if __name__ == "__main__":
    main()
