#!/usr/bin/env python3
"""Numerical check of step 3c: Chebyshev step on ∏ (x² − 2).

Tests, before formalization, the statements of `lean/Erdos372/ChebyshevStep.lean`. Notation:
f(x) = x² − 2, I = [3, X], A = {x ∈ I : P(f(x)) > X + 1}, Λ = von Mangoldt, χ = χ₈,
N_X(d) = #{x ∈ I : d ∣ f(x)}, weight g_X(d) = Λ(d) if d ≤ X + 1 or d not prime, 0 otherwise,
sm_X(x) = Σ_{d ∣ f(x)} g_X(d) ("smooth part": log f(x) minus the log p of the p > X + 1).

1. exchange of sums: Σ_{x ∈ I} sm_X(x) = Σ_{d ≤ X²} g_X(d) N_X(d);
2. 0 ≤ sm_X(x) ≤ log f(x), with equality if x ∉ A, and log q ≤ sm_X(x) for every prime
   q ≤ X + 1 that divides f(x);
3. upper bound (lemma 8 of the critique, version without the dichotomy):
   Σ_{d ≤ X+1} g N ≤ X (log(X + 1) + 7 log 4 + 34) + 2 (log 4 + 4)(X + 1),
   Σ_{X+1 < d ≤ X²} g N ≤ 2 (ψ(X²) − θ(X²)) ≤ 2 · 3 (log 4 + 4) · X (Mathlib's constant),
   hence Σ_{x ∈ I} sm_X(x) ≤ X log X + C X with C = 1 + 7 log 4 + 34 + 4 (log 4 + 4) + 6 (log 4 + 4);
4. Σ_{x ∈ I} log f(x) ≥ 2 X log X − 3 X;
5. (★): X log X − (C + 3) X + Σ_{x ∈ A} sm_X(x) ≤ 2 log X · |A|.

Also prints the empirical constants, to measure the margin (the constants of the proof are
large; only their independence of X matters).

Usage: python3 scripts/check_chebyshev_step.py [--quick]
  (every X ≤ 1500 and a few X up to 10⁴ by default; X ≤ 400 with --quick)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4
C_U = 7 * LOG4 + 34                # lemma 6 (#18)
C_SQRT = 3 * C_PSI                 # ψ − θ ≤ C √x (Mathlib, psi_sub_theta_le_mul_sqrt)
C_SM = 1 + C_U + 4 * C_PSI + 2 * C_SQRT
C_STAR = C_SM + 3


def chi(n):
    r = n % 8
    return 1 if r in (1, 7) else (-1 if r in (3, 5) else 0)


def primes_up_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(sieve[p * p :: p]))
    return [p for p in range(n + 1) if sieve[p]]


def factorize(n, primes):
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


def main():
    quick = "--quick" in sys.argv
    xmax = 400 if quick else 10**4
    all_up_to = 400 if quick else 1500
    primes = primes_up_to(xmax + 2)
    factors = {x: factorize(x * x - 2, primes) for x in range(3, xmax + 1)}

    # ψ(y) − θ(y) = Σ_{p^j ≤ y, j ≥ 2} log p
    def psi_minus_theta(y):
        s = 0.0
        for p in primes_up_to(math.isqrt(y)):
            pj = p * p
            while pj <= y:
                s += math.log(p)
                pj *= p
        return s

    values_X = list(range(3, all_up_to + 1))
    if not quick:
        values_X += list(range(2000, xmax + 1, 1000))

    c_sm_emp, c_star_emp, count = -math.inf, -math.inf, 0
    for X in values_X:
        sum_sm, sum_log, sum_A, card_A = 0.0, 0.0, 0.0, 0
        part1, part2 = 0.0, 0.0      # Σ g N over d ≤ X + 1 and over d > X + 1
        for x in range(3, X + 1):
            f = x * x - 2
            log_f = math.log(f)
            sm = 0.0
            pmax = 1
            for p, v in factors[x]:
                pmax = max(pmax, p)
                # d = p^j, j = 1..v: weight log p if p^j ≤ X + 1 or j ≥ 2
                for j in range(1, v + 1):
                    if p ** j <= X + 1:
                        sm += math.log(p)
                        part1 += math.log(p)
                    elif j >= 2:
                        sm += math.log(p)
                        part2 += math.log(p)
            # 2.
            assert -1e-9 <= sm <= log_f + 1e-9, (X, x)
            in_A = pmax > X + 1
            if not in_A:
                assert abs(sm - log_f) < 1e-9, (X, x)
            for q, _ in factors[x]:
                if q <= X + 1:
                    assert math.log(q) <= sm + 1e-9, (X, x, q)
            sum_sm += sm
            sum_log += log_f
            if in_A:
                sum_A += sm
                card_A += 1
        # 1. exchange of sums: Σ_d g N = part1 + part2 (computed by grouping by d)
        assert abs(sum_sm - (part1 + part2)) < 1e-6 * max(1.0, sum_sm), X
        # 3. the two intermediate upper bounds and the final upper bound
        bound1 = X * (math.log(X + 1) + C_U) + 2 * C_PSI * (X + 1)
        assert part1 <= bound1, (X, part1, bound1)
        pmt = psi_minus_theta(X * X)
        assert part2 <= 2 * pmt + 1e-9, (X, part2, pmt)
        assert pmt <= C_SQRT * X, (X, pmt)
        assert sum_sm <= X * math.log(X) + C_SM * X, X
        c_sm_emp = max(c_sm_emp, (sum_sm - X * math.log(X)) / X)
        # 4.
        assert 2 * X * math.log(X) - 3 * X <= sum_log, X
        # 5. (★)
        left = X * math.log(X) - C_STAR * X + sum_A
        assert left <= 2 * math.log(X) * card_A + 1e-9, X
        c_star_emp = max(c_star_emp, (X * math.log(X) + sum_A - 2 * math.log(X) * card_A) / X)
        count += 1
    print(f"1, 2. exchange of sums and properties of sm: as claimed for {count} values of X "
          f"(X ≤ {max(values_X)})")
    print(f"3. Σ sm ≤ X log X + C X: constant of the proof {C_SM:.1f}, "
          f"maximal empirical value {c_sm_emp:.3f}")
    print("4. Σ log(x² − 2) ≥ 2 X log X − 3 X: as claimed")
    print(f"5. (★): constant of the proof {C_STAR:.1f}, minimal empirical constant "
          f"{c_star_emp:.3f}")
    print("OK")


if __name__ == "__main__":
    main()
