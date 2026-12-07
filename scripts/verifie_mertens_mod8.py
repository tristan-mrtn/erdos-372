#!/usr/bin/env python3
"""Vérification numérique de l'étape 2c : Mertens pour les premiers ≡ ±1 (mod 8), majoration.

Teste, avant formalisation, les énoncés de `lean/Erdos372/MertensMod8.lean`
(χ = χ₈, Λ = fonction de von Mangoldt, L(M) = Σ_{m ≤ M} χ(m)/m) :

1. identité de convolution : Σ_{n ≤ N} χ(n) log n / n = Σ_{d ≤ N} χ(d) Λ(d)/d · L(⌊N/d⌋) ;
2. |L(⌊N/d⌋) − L(N)| ≤ 2d/N pour 1 ≤ d ≤ N ;
3. ψ(N) = Σ_{d ≤ N} Λ(d) ≤ (log 4 + 4) N (borne de Mathlib) ;
4. lemme 5 : |Σ_{d ≤ N} χ(d) Λ(d)/d| ≤ 3 (2 + 2 (log 4 + 4)) ;
5. Mertens pour Λ : Σ_{d ≤ N} Λ(d)/d ≤ log N + log 4 + 4 ;
6. lemme 6 : Σ_{d ≤ N} (1 + χ(d)) Λ(d)/d ≤ log N + 7 log 4 + 34, et la même borne pour la
   somme sur les seuls premiers Σ_{p ≤ N} (1 + χ(p)) log p / p.

Affiche aussi les valeurs atteintes, pour mesurer la marge des constantes (non optimisées).

Usage : python3 scripts/verifie_mertens_mod8.py [--rapide]
  (N ≤ 10⁶ par défaut, N ≤ 10⁵ avec --rapide, utilisé par la CI)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4                    # ψ(N) ≤ C_PSI · N
C_LEMME5 = 3 * (2 + 2 * C_PSI)      # |Σ χ Λ / d| ≤ C_LEMME5
C_LAMBDA = LOG4 + 4                 # Σ Λ / d ≤ log N + C_LAMBDA
C_LEMME6 = 7 * LOG4 + 34            # Σ (1 + χ) Λ / d ≤ log N + C_LEMME6
assert abs(C_LAMBDA + C_LEMME5 - C_LEMME6) < 1e-12


def chi(n):
    r = n % 8
    if r in (1, 7):
        return 1
    if r in (3, 5):
        return -1
    return 0


def von_mangoldt(nmax):
    """Λ(n) pour n ≤ nmax, et la liste des n premiers (crible du plus petit facteur premier)."""
    spf = list(range(nmax + 1))
    for p in range(2, math.isqrt(nmax) + 1):
        if spf[p] == p:
            for m in range(p * p, nmax + 1, p):
                if spf[m] == m:
                    spf[m] = p
    lam = [0.0] * (nmax + 1)
    premier = [False] * (nmax + 1)
    for n in range(2, nmax + 1):
        p = spf[n]
        premier[n] = p == n
        m = n
        while m % p == 0:
            m //= p
        if m == 1:
            lam[n] = math.log(p)
    return lam, premier


def main():
    nmax = 10**5 if "--rapide" in sys.argv else 10**6
    lam, premier = von_mangoldt(nmax)

    # Sommes partielles, indexées par N (valeur 0 en N = 0).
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
        P[n] = P[n - 1] + ((1 + c) * math.log(n) / n if premier[n] else 0.0)

    # 1. Identité de convolution (lemme 4), sur un échantillon de N.
    echantillon = sorted(set(range(1, 301)) | {1000, 4096, 10007, 65536, nmax})
    ecart_max = 0.0
    for N in echantillon:
        droite = sum(chi(d) * lam[d] / d * L[N // d] for d in range(1, N + 1))
        ecart = abs(T[N] - droite)
        assert ecart <= 1e-8 * max(1.0, abs(T[N])), (N, T[N], droite)
        ecart_max = max(ecart_max, ecart)
    print(f"1. identité de convolution : vérifiée pour {len(echantillon)} valeurs de N "
          f"(écart maximal {ecart_max:.1e})")

    # 2. |L(⌊N/d⌋) − L(N)| ≤ 2d/N, pour tous les d ≤ N, sur un échantillon de N.
    rapport_max = 0.0
    for N in sorted(set(range(1, 2001)) | {10007, nmax}):
        for d in range(1, N + 1):
            ecart = abs(L[N // d] - L[N])
            assert ecart <= 2 * d / N + 1e-12, (N, d)
            rapport_max = max(rapport_max, ecart / (2 * d / N))
    print(f"2. |L(N/d) − L(N)| ≤ 2d/N : vérifiée (rapport maximal à la borne {rapport_max:.3f})")

    # 3. à 6. : pour tous les N ≤ nmax.
    def maximum(f):
        """(max de f(N) pour 1 ≤ N ≤ nmax, un N où il est atteint)."""
        return max((f(N), N) for N in range(1, nmax + 1))

    r_psi, n_psi = maximum(lambda N: psi[N] / N)
    assert r_psi <= C_PSI
    s_max, n_s = maximum(lambda N: abs(S[N]))
    assert s_max <= C_LEMME5
    a_max, n_a = maximum(lambda N: A[N] - math.log(N))
    assert a_max <= C_LAMBDA
    u_max, n_u = maximum(lambda N: U[N] - math.log(N))
    assert u_max <= C_LEMME6
    p_max, n_p = maximum(lambda N: P[N] - math.log(N))
    assert p_max <= C_LEMME6
    assert all(P[N] <= U[N] + 1e-12 for N in range(1, nmax + 1))
    print(f"3. max ψ(N)/N = {r_psi:.4f}, en N = {n_psi} (borne log 4 + 4 = {C_PSI:.4f})")
    print(f"4. max |Σ χ(d)Λ(d)/d| = {s_max:.4f}, en N = {n_s} (borne du lemme 5 : "
          f"{C_LEMME5:.2f}) ; valeur en N = {nmax} : {S[nmax]:.4f}")
    print(f"5. max (Σ Λ(d)/d − log N) = {a_max:.4f}, en N = {n_a} (borne log 4 + 4 = "
          f"{C_LAMBDA:.4f}) ; valeur en N = {nmax} : {A[nmax] - math.log(nmax):.4f}")
    print(f"6. max (Σ (1 + χ(d))Λ(d)/d − log N) = {u_max:.4f}, en N = {n_u} ; sur les premiers "
          f"seuls : {p_max:.4f}, en N = {n_p} (borne du lemme 6 : {C_LEMME6:.2f}) ; "
          f"valeurs en N = {nmax} : {U[nmax] - math.log(nmax):.4f} et "
          f"{P[nmax] - math.log(nmax):.4f}")
    print(f"OK : énoncés de l'étape 2c vérifiés pour N ≤ {nmax}")


if __name__ == "__main__":
    main()
