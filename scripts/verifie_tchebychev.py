#!/usr/bin/env python3
"""Vérification numérique de l'étape 3c : étape de Tchebychev sur ∏ (x² − 2).

Teste, avant formalisation, les énoncés de `lean/Erdos372/Tchebychev.lean`. Notations :
f(x) = x² − 2, I = [3, X], A = {x ∈ I : P(f(x)) > X + 1}, Λ = von Mangoldt, χ = χ₈,
N_X(d) = #{x ∈ I : d ∣ f(x)}, poids g_X(d) = Λ(d) si d ≤ X + 1 ou d non premier, 0 sinon,
sm_X(x) = Σ_{d ∣ f(x)} g_X(d) (« partie lisse » : log f(x) moins les log p des p > X + 1).

1. échange de sommes : Σ_{x ∈ I} sm_X(x) = Σ_{d ≤ X²} g_X(d) N_X(d) ;
2. 0 ≤ sm_X(x) ≤ log f(x), avec égalité si x ∉ A, et log q ≤ sm_X(x) pour tout premier
   q ≤ X + 1 qui divise f(x) ;
3. majoration (lemme 8 de la critique, version sans dichotomie) :
   Σ_{d ≤ X+1} g N ≤ X (log(X + 1) + 7 log 4 + 34) + 2 (log 4 + 4)(X + 1),
   Σ_{X+1 < d ≤ X²} g N ≤ 2 (ψ(X²) − θ(X²)) ≤ 2 · 3 (log 4 + 4) · X (constante de Mathlib),
   d'où Σ_{x ∈ I} sm_X(x) ≤ X log X + C X avec C = 1 + 7 log 4 + 34 + 4 (log 4 + 4) + 6 (log 4 + 4) ;
4. Σ_{x ∈ I} log f(x) ≥ 2 X log X − 3 X ;
5. (★) : X log X − (C + 3) X + Σ_{x ∈ A} sm_X(x) ≤ 2 log X · |A|.

Affiche aussi les constantes empiriques, pour mesurer la marge (les constantes de la preuve sont
larges ; seule compte leur indépendance en X).

Usage : python3 scripts/verifie_tchebychev.py [--rapide]
  (tous les X ≤ 1500 et quelques X jusqu'à 10⁴ par défaut ; X ≤ 400 avec --rapide)
"""

import math
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4
C_U = 7 * LOG4 + 34                # lemme 6 (#18)
C_SQRT = 3 * C_PSI                 # ψ − θ ≤ C √x (Mathlib, psi_sub_theta_le_mul_sqrt)
C_SM = 1 + C_U + 4 * C_PSI + 2 * C_SQRT
C_STAR = C_SM + 3


def chi(n):
    r = n % 8
    return 1 if r in (1, 7) else (-1 if r in (3, 5) else 0)


def premiers_jusqua(n):
    crible = bytearray([1]) * (n + 1)
    crible[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if crible[p]:
            crible[p * p :: p] = bytearray(len(crible[p * p :: p]))
    return [p for p in range(n + 1) if crible[p]]


def factorise(n, premiers):
    res = []
    for p in premiers:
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
    rapide = "--rapide" in sys.argv
    xmax = 400 if rapide else 10**4
    tous_jusqua = 400 if rapide else 1500
    premiers = premiers_jusqua(xmax + 2)
    facteurs = {x: factorise(x * x - 2, premiers) for x in range(3, xmax + 1)}

    # ψ(y) − θ(y) = Σ_{p^j ≤ y, j ≥ 2} log p
    def psi_moins_theta(y):
        s = 0.0
        for p in premiers_jusqua(math.isqrt(y)):
            pj = p * p
            while pj <= y:
                s += math.log(p)
                pj *= p
        return s

    valeurs_X = list(range(3, tous_jusqua + 1))
    if not rapide:
        valeurs_X += list(range(2000, xmax + 1, 1000))

    c_sm_emp, c_star_emp, nb = -math.inf, -math.inf, 0
    for X in valeurs_X:
        somme_sm, somme_log, somme_A, card_A = 0.0, 0.0, 0.0, 0
        part1, part2 = 0.0, 0.0      # Σ g N sur d ≤ X + 1 et sur d > X + 1
        for x in range(3, X + 1):
            f = x * x - 2
            log_f = math.log(f)
            sm = 0.0
            pmax = 1
            for p, v in facteurs[x]:
                pmax = max(pmax, p)
                # d = p^j, j = 1..v : poids log p si p^j ≤ X + 1 ou j ≥ 2
                for j in range(1, v + 1):
                    if p ** j <= X + 1:
                        sm += math.log(p)
                        part1 += math.log(p)
                    elif j >= 2:
                        sm += math.log(p)
                        part2 += math.log(p)
            # 2.
            assert -1e-9 <= sm <= log_f + 1e-9, (X, x)
            dans_A = pmax > X + 1
            if not dans_A:
                assert abs(sm - log_f) < 1e-9, (X, x)
            for q, _ in facteurs[x]:
                if q <= X + 1:
                    assert math.log(q) <= sm + 1e-9, (X, x, q)
            somme_sm += sm
            somme_log += log_f
            if dans_A:
                somme_A += sm
                card_A += 1
        # 1. échange de sommes : Σ_d g N = part1 + part2 (calculé en regroupant par d)
        assert abs(somme_sm - (part1 + part2)) < 1e-6 * max(1.0, somme_sm), X
        # 3. les deux majorations intermédiaires et la majoration finale
        borne1 = X * (math.log(X + 1) + C_U) + 2 * C_PSI * (X + 1)
        assert part1 <= borne1, (X, part1, borne1)
        pmt = psi_moins_theta(X * X)
        assert part2 <= 2 * pmt + 1e-9, (X, part2, pmt)
        assert pmt <= C_SQRT * X, (X, pmt)
        assert somme_sm <= X * math.log(X) + C_SM * X, X
        c_sm_emp = max(c_sm_emp, (somme_sm - X * math.log(X)) / X)
        # 4.
        assert 2 * X * math.log(X) - 3 * X <= somme_log, X
        # 5. (★)
        gauche = X * math.log(X) - C_STAR * X + somme_A
        assert gauche <= 2 * math.log(X) * card_A + 1e-9, X
        c_star_emp = max(c_star_emp, (X * math.log(X) + somme_A - 2 * math.log(X) * card_A) / X)
        nb += 1
    print(f"1, 2. échange de sommes et propriétés de sm : conformes pour {nb} valeurs de X "
          f"(X ≤ {max(valeurs_X)})")
    print(f"3. Σ sm ≤ X log X + C X : constante de la preuve {C_SM:.1f}, "
          f"valeur empirique maximale {c_sm_emp:.3f}")
    print("4. Σ log(x² − 2) ≥ 2 X log X − 3 X : conforme")
    print(f"5. (★) : constante de la preuve {C_STAR:.1f}, constante empirique minimale "
          f"{c_star_emp:.3f}")
    print("OK")


if __name__ == "__main__":
    main()
