#!/usr/bin/env python3
"""Vérification numérique de l'étape 3d : blocs de premiers q ≡ ±1 (mod 8).

Teste, avant formalisation, les énoncés de `lean/Erdos372/Blocs.lean`. Notations : Λ = von
Mangoldt, χ = χ₈, F(d) = (1 + χ(d)) Λ(d)/d, bloc(N) = {q premier : N < q ≤ N², q ≡ ±1 (mod 8)}.

1. Mertens pour Λ, minoration : Σ_{d ≤ N} Λ(d)/d ≥ log N − 1 (N ≥ 1), à partir de
   Σ_{d ≤ N} Λ(d) ⌊N/d⌋ = log N! et de log N! ≥ N log N − N ;
2. pour un premier q ≠ 2 : 1 + χ(q) = 2 si q ≡ ±1 (mod 8), 0 sinon ;
3. minoration sur un bloc : Σ_{N < d ≤ N²} F(d) ≥ log N − (13 log 4 + 65) (N ≥ 1), via
   Σ_{d ≤ N²} F ≥ 2 log N − 1 − 3 (2 + 2 (log 4 + 4)) et Σ_{d ≤ N} F ≤ log N + 7 log 4 + 34 ;
4. majoration sur un bloc (N ≥ 2), terme à terme puis en somme :
   F(q) ≤ 4 log N · [q ≡ ±1 (mod 8)]/q pour q premier, F(d) ≤ (2/N) Λ(d) pour d non premier,
   Σ_{N < d ≤ N²} F ≤ 4 log N · Σ_{q ∈ bloc(N)} 1/q + 2 B, où B N majore ψ(N²) − θ(N²)
   (ici B = 3 (log 4 + 4), la constante de la preuve de Mathlib) ;
5. conséquence : Σ_{q ∈ bloc(N)} 1/q ≥ 1/8 dès que log N ≥ 2 (13 log 4 + 65 + 2B) (seuil
   astronomique, non testable ; on affiche la valeur minimale observée de Σ_{bloc(N)} 1/q) ;
6. récurrence : des blocs disjoints successifs donnent un ensemble S de premiers ≡ ±1 (mod 8),
   tous > K, de somme Σ 1/q aussi grande qu'on veut (illustration avec K = 3).

Usage : python3 scripts/verifie_blocs.py [--rapide]
  (N ≤ 1000, donc d ≤ 10⁶, par défaut ; N ≤ 100 avec --rapide)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4                   # ψ(x) ≤ (log 4 + 4) x (Mathlib)
B_CHI = 3 * (2 + 2 * C_PSI)        # lemme 5 (#18) : |Σ χ Λ/d| ≤ B_CHI
C_U = 7 * LOG4 + 34                # lemme 6 (#18)
C_0 = 13 * LOG4 + 65               # minoration sur un bloc
B_SQRT = 3 * C_PSI                 # ψ − θ ≤ B √x (constante de la preuve de Mathlib)
EPS = 1e-9


def chi(n):
    r = n % 8
    return 1 if r in (1, 7) else (-1 if r in (3, 5) else 0)


def crible(n):
    est_premier = bytearray([1]) * (n + 1)
    est_premier[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if est_premier[p]:
            est_premier[p * p :: p] = bytearray(len(est_premier[p * p :: p]))
    return est_premier


def main():
    rapide = "--rapide" in sys.argv
    nmax = 100 if rapide else 1000
    m = nmax * nmax
    est_premier = crible(m)
    premiers = [p for p in range(2, m + 1) if est_premier[p]]
    lam = [0.0] * (m + 1)
    for p in premiers:
        lp = math.log(p)
        pk = p
        while pk <= m:
            lam[pk] = lp
            pk *= p

    # sommes partielles
    s_lam_div = [0.0] * (m + 1)      # Σ_{d ≤ x} Λ(d)/d
    s_f = [0.0] * (m + 1)            # Σ_{d ≤ x} (1 + χ(d)) Λ(d)/d
    s_chi = [0.0] * (m + 1)          # Σ_{d ≤ x} χ(d) Λ(d)/d
    s_np = [0.0] * (m + 1)           # Σ_{d ≤ x, d non premier} Λ(d) = ψ(x) − θ(x)
    s_f_np = [0.0] * (m + 1)         # Σ_{d ≤ x, d non premier} F(d)
    s_inv_q = [0.0] * (m + 1)        # Σ_{q ≤ x premier, q ≡ ±1 (8)} 1/q
    a = b = c = e = g = h = 0.0
    for d in range(1, m + 1):
        ld = lam[d]
        if ld:
            a += ld / d
            b += (1 + chi(d)) * ld / d
            c += chi(d) * ld / d
            if not est_premier[d]:
                e += ld
                g += (1 + chi(d)) * ld / d
        if est_premier[d] and d % 8 in (1, 7):
            h += 1 / d
        s_lam_div[d], s_f[d], s_chi[d], s_np[d], s_f_np[d], s_inv_q[d] = a, b, c, e, g, h

    # 1. Mertens pour Λ, minoration ; identité Σ Λ(d) ⌊N/d⌋ = log N! (contrôle ponctuel)
    marge1 = min(s_lam_div[n] - (math.log(n) - 1) for n in range(1, m + 1))
    assert marge1 >= -EPS, marge1
    for n in list(range(1, 200)) + [10**3, 10**4]:
        if n > m:
            continue
        gauche = sum(lam[d] * (n // d) for d in range(1, n + 1))
        assert abs(gauche - math.lgamma(n + 1)) < 1e-6 * max(1, n), n
    print(f"1. Σ_{{d ≤ N}} Λ(d)/d ≥ log N − 1 : {m} valeurs de N conformes, marge minimale {marge1:.3f}")

    # 2. 1 + χ(q) pour q premier ≠ 2
    for q in premiers:
        if q != 2:
            assert 1 + chi(q) == (2 if q % 8 in (1, 7) else 0), q
    print(f"2. 1 + χ(q) ∈ {{0, 2}} selon q mod 8 : {len(premiers) - 1} premiers impairs conformes")

    # 3. minoration sur un bloc, avec les bornes intermédiaires
    marge3 = math.inf
    for n in range(1, nmax + 1):
        n2 = n * n
        assert abs(s_chi[n2]) <= B_CHI + EPS
        assert s_f[n2] >= 2 * math.log(n) - 1 - B_CHI - EPS
        assert s_f[n] <= math.log(n) + C_U + EPS
        bloc = s_f[n2] - s_f[n]
        assert bloc >= math.log(n) - C_0 - EPS, n
        marge3 = min(marge3, bloc - math.log(n))
    print(f"3. Σ_{{N < d ≤ N²}} F ≥ log N − {C_0:.1f} : N ≤ {nmax} conformes "
          f"(empiriquement Σ ≥ log N {marge3:+.3f})")

    # 4. majoration sur un bloc, terme à terme et en somme
    termes = 0
    for n in range(2, nmax + 1):
        n2 = n * n
        ln = math.log(n)
        for d in range(n + 1, n2 + 1):
            if not lam[d]:
                continue
            f = (1 + chi(d)) * lam[d] / d
            if est_premier[d]:
                borne = 4 * ln / d if d % 8 in (1, 7) else 0.0
            else:
                borne = 2 / n * lam[d]
            assert f <= borne + EPS, (n, d)
            termes += 1
        somme_q = s_inv_q[n2] - s_inv_q[n]
        np_bloc = s_f_np[n2] - s_f_np[n]
        assert np_bloc <= 2 / n * s_np[n2] + EPS, n
        assert s_np[n2] <= B_SQRT * n + EPS, n
        assert s_f[n2] - s_f[n] <= 4 * ln * somme_q + 2 * B_SQRT + EPS, n
    print(f"4. majorations terme à terme ({termes} couples (N, d)) et en somme : N ≤ {nmax} conformes")

    # 5. seuil et valeurs observées
    seuil = 2 * (C_0 + 2 * B_SQRT)
    mini = min((s_inv_q[n * n] - s_inv_q[n], n) for n in range(3, nmax + 1))
    print(f"5. seuil de la preuve : log N ≥ {seuil:.1f} ; observé : Σ_{{bloc(N)}} 1/q ≥ {mini[0]:.3f} "
          f"pour 3 ≤ N ≤ {nmax} (minimum en N = {mini[1]})")
    assert mini[0] >= 1 / 8

    # 6. récurrence : blocs disjoints successifs au-dessus de K et de max S
    k, cible = 3, 0.5
    s, total, n = [], 0.0, 3
    while total < cible:
        n = max(n, k, max(s, default=0))
        assert n * n <= m, "bloc trop grand pour l'illustration"
        bloc = [q for q in range(n + 1, n * n + 1) if est_premier[q] and q % 8 in (1, 7)]
        assert all(q > n >= x for q in bloc for x in s + [k])
        s += bloc
        total += sum(1 / q for q in bloc)
        n = n * n
    assert len(set(s)) == len(s) and all(q > k for q in s)
    print(f"6. récurrence (K = {k}) : {len(s)} premiers ≡ ±1 (mod 8), Σ 1/q = {total:.3f} ≥ {cible}")
    print("OK")


if __name__ == "__main__":
    main()
