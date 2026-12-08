"""Numerical check of the elementary proof proposed by Claude Fable 5.2 in round 1
(batch msgbatch_01WVAqFMQ3z7Etdihiz7tfe1, answers t1, t2, t4 and t5).

Family: n = x² − 2, n + 1 = (x − 1)(x + 1), n + 2 = x² (Balog's family, 2001).
Idea common to the four answers:
  - A: the x of [3, X] such that x² − 2 has a prime factor > X + 1; then P(n) > P(n + 1);
  - M: the "peaks" x, with P(x) > P(x − 1) and P(x) > P(x + 1); outside M, P(n + 1) > P(n + 2);
  - two peaks are never adjacent, so |M| <= X/2; Chebyshev gives |A| >= (1/2 − o(1))X;
  - one more argument (rare bounded cofactors: t1, t5; Turán's second moment: t2, t4)
    gives |A| > X/2, so A \\ M is not empty.

The script fails (AssertionError) if an exact claim is contradicted. Asymptotic quantities
(densities, constants) are printed for reading: a finite computation does not prove an
asymptotic claim, it can only make it credible or refute it.

Usage: python3 scripts/check_x2_minus_2.py [--quick]   (no external dependency)
"""
import math
import sys

QUICK = "--quick" in sys.argv
X_MAX = 100_000 if QUICK else 1_000_000
SIZES = [10**3, 10**4, 10**5] + ([] if QUICK else [10**6])
Y_MERTENS = [10**3, 10**4, 10**5, 10**6] + ([] if QUICK else [10**7])


def primes_up_to(n):
    """List of the primes <= n (sieve of Eratosthenes)."""
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = bytearray(len(range(p * p, n + 1, p)))
    return [p for p in range(n + 1) if is_prime[p]]


def largest_factor_up_to(n, primes):
    """P(m) for 0 <= m <= n, with P(0) = 0 and P(1) = 1 (as Nat.maxPrimeFac)."""
    P = list(range(n + 1))
    P[0], P[1] = 0, 1
    for p in primes:
        if p > n:
            break
        P[p::p] = [p] * len(range(p, n + 1, p))
    return P


def roots_of_2(p):
    """The r of [0, p) with r² ≡ 2 (mod p), for p prime (Tonelli-Shanks)."""
    if p == 2:
        return [0]
    if pow(2, (p - 1) // 2, p) != 1:
        return []
    q, s = p - 1, 0
    while q % 2 == 0:
        q, s = q // 2, s + 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(2, q, p), pow(2, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2, i = t2 * t2 % p, i + 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return sorted({r, p - r})


def largest_factor(n):
    """P(n) by trial division (for small n)."""
    if n < 2:
        return n
    largest, d = 1, 2
    while d * d <= n:
        while n % d == 0:
            largest, n = d, n // d
        d += 1
    return max(largest, n) if n > 1 else largest


# ---------------------------------------------------------------------------------------
primes = primes_up_to(max(X_MAX + 1, 1000))
P = largest_factor_up_to(X_MAX + 1, primes)

# Sieve of x² − 2 by the primes <= X_MAX + 1: only 2 and the p ≡ ±1 (mod 8) divide it.
rest = [x * x - 2 for x in range(X_MAX + 1)]
largest_small = [1] * (X_MAX + 1)          # largest prime <= X_MAX + 1 dividing x² − 2
for p in primes:
    if p > X_MAX + 1:
        break
    for r in roots_of_2(p):
        for x in range(r, X_MAX + 1, p):
            if x < 2:
                continue
            v = rest[x]
            while v % p == 0:
                v //= p
            rest[x] = v
            largest_small[x] = p
for x in range(2, X_MAX + 1):
    # What remains has only factors > X_MAX + 1 and is less than (X_MAX + 1)²: 1 or a prime.
    assert rest[x] == 1 or rest[x] > X_MAX + 1, x
PF = [0, 0] + [rest[x] if rest[x] > 1 else largest_small[x] for x in range(2, X_MAX + 1)]  # P(x² − 2)
# Check of the sieve against a direct factorization.
for x in list(range(2, 3000)) + list(range(X_MAX - 200, X_MAX + 1)):
    assert PF[x] == largest_factor(x * x - 2), x
print(f"Sieve of x² − 2 up to x = {X_MAX}: done, checked by direct factorization on 3,200 values.")

# 1. Small cases quoted in the answers (t1, t2, t4, t5).
sols_20 = [x for x in range(3, 21) if PF[x] > max(P[x - 1], P[x + 1]) > P[x]]
assert sols_20 == [4, 6, 8, 9, 12, 14, 15, 16, 18, 20], sols_20
assert [x * x - 2 for x in sols_20[:9]] == [14, 34, 62, 79, 142, 194, 223, 254, 322]
A_20 = [x for x in range(3, 21) if PF[x] > 21]
M_20 = [x for x in range(3, 21) if P[x] > P[x - 1] and P[x] > P[x + 1]]
assert len(A_20) == 13 and M_20 == [3, 5, 7, 11, 13, 17, 19], (A_20, M_20)
print("1. Small cases: solutions x <= 20, |A| = 13 and M = {3, 5, 7, 11, 13, 17, 19} for X = 20 (t1): "
      "as claimed.")

# 2. Roots of s² ≡ 2 modulo p^j (t2, t4): 2 if p ≡ ±1 (mod 8), 0 if p ≡ ±3 (mod 8), none mod 4.
for p, jmax in [(p, 1) for p in primes if p < 1000] + [(p, 2) for p in primes if p < 100] + \
        [(p, 3) for p in primes if p < 40]:
    q = p ** jmax
    n_roots = sum(1 for s in range(q) if (s * s - 2) % q == 0)
    expected = (1 if jmax == 1 else 0) if p == 2 else (2 if p % 8 in (1, 7) else 0)
    assert n_roots == expected, (p, jmax, n_roots)
print("2. Roots of s² ≡ 2 mod p^j (p < 1000, j = 1; p < 100, j = 2; p < 40, j = 3): as claimed.")

# 3. Peaks: never two adjacent ones (exact claim); density printed.
peak = [False] * (X_MAX + 1)
for x in range(3, X_MAX + 1):
    peak[x] = P[x] > P[x - 1] and P[x] > P[x + 1]
assert not any(peak[x] and peak[x + 1] for x in range(3, X_MAX)), "two adjacent peaks"
print("3. No pair of adjacent peaks up to", X_MAX)

# 4. Key lemma (exact): x ∈ A and x not a peak  =>  n = x² − 2 is a solution.
failures = [x for x in range(3, X_MAX + 1)
            if PF[x] > X_MAX + 1 and not peak[x] and not (PF[x] > max(P[x - 1], P[x + 1]) > P[x])]
assert not failures, failures[:10]
print("4. Every x of A outside the peaks gives a solution (x <= X_MAX): no failure.")

# 5. Densities and constants, for each X.
print("\n5. Densities (A: prime factor of x² − 2 > X + 1; M: peaks; pattern: solutions)")
print(f"   {'X':>8} {'|A|/X':>7} {'|M|/X':>7} {'|A∖M|/X':>8} {'pattern/X':>9}"
      f" {'Step1':>7} {'Cheb.':>7} {'s≤10':>6} {'s≤100':>6} {'s≤1000':>7}")
for X in SIZES:
    A = [x for x in range(3, X + 1) if PF[x] > X + 1]
    in_A = set(A)
    nM = sum(1 for x in range(3, X + 1) if peak[x])
    nAM = sum(1 for x in A if not peak[x])
    nsol = sum(1 for x in range(3, X + 1) if PF[x] > max(P[x - 1], P[x + 1]) > P[x])
    # Step 1 (t1, t2, t4, t5): (Σ log s_x − X log X)/X must stay bounded.
    log_s = sum(math.log(x * x - 2) - (math.log(PF[x]) if x in in_A else 0.0) for x in range(3, X + 1))
    step1 = (log_s - X * math.log(X)) / X
    # Chebyshev budget (t5, L3): (X log X − Σ_A log p_x)/X must stay bounded.
    cheb = (X * math.log(X) - sum(math.log(PF[x]) for x in A)) / X
    # Step 3 (t1): the x of A with a bounded cofactor become rare.
    cof = [(x * x - 2) // PF[x] for x in A]
    rare = [sum(1 for s in cof if s <= K) / X for K in (10, 100, 1000)]
    print(f"   {X:>8} {len(A)/X:7.4f} {nM/X:7.4f} {nAM/X:8.4f} {nsol/X:9.4f}"
          f" {step1:7.3f} {cheb:7.3f} {rare[0]:6.3f} {rare[1]:6.3f} {rare[2]:7.3f}")
    assert len(A) > X / 2 and nAM > 0 and nsol >= nAM

# 6. Turán's second moment (t2, t4) with ε = 1/100: |E|/X <= 1/μ and variance <= μX + small.
print("\n6. Turán (t2, t4): primes q ≡ ±1 (mod 8) in (X^0.01, X^(1/3)]")
for X in SIZES:
    Q = [q for q in primes if X ** 0.01 < q <= X ** (1 / 3) and q % 8 in (1, 7)]
    mu = sum(2 / q for q in Q)
    omega = [0] * (X + 1)
    for q in Q:
        for r in roots_of_2(q):
            for x in range(r, X + 1, q):
                omega[x] += 1
    xs = range(2, X + 1)
    without = sum(1 for x in xs if omega[x] == 0)
    variance = sum((omega[x] - mu) ** 2 for x in xs)
    print(f"   X = {X:>8}: μ = {mu:5.3f}, |E|/X = {without / X:6.4f} (bound 1/μ = {1 / mu:6.4f}),"
          f" Σ(ω − μ)²/(μX) = {variance / (mu * X):6.4f}")
    assert without / X <= 1 / mu

# 7. Mertens for p ≡ ±1 (mod 8) (lemma M of t4, lemma 2 of t2): R(y) − ½ log y bounded.
print("\n7. Mertens mod 8: R(y) = Σ_{p <= y, p ≡ ±1 (8)} log p / p")
primes_m = primes_up_to(max(Y_MERTENS))
values = []
for y in Y_MERTENS:
    R = sum(math.log(p) / p for p in primes_m if p <= y and p % 8 in (1, 7))
    values.append(R - 0.5 * math.log(y))
    print(f"   y = {y:>9}: R(y) − ½ log y = {values[-1]: .4f}")
assert max(values) - min(values) < 0.5

# 8. Consistency with the families p^K (t1, §5.6): failures K = 16, 22, 26 for p = 2.
for k, a, b in [(15, 151, 257), (21, 337, 683), (25, 1801, 8191)]:
    assert largest_factor(2**k - 1) == a and largest_factor(2**(k + 1) - 1) == b
print("\n8. P(2^15 − 1) = 151 < 257, P(2^21 − 1) = 337 < 683, P(2^25 − 1) = 1801 < 8191: as claimed.")
print("\nOK: every exact claim is checked.")
