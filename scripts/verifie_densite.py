#!/usr/bin/env python3
"""Vérification numérique de l'étape 3e : assemblage de HypDensite.

Teste, avant formalisation, les ingrédients de `lean/Erdos372/Densite.lean`. Notations :
f(x) = x² − 2, A = A_X = {x ∈ [3, X] : P(f(x)) > X + 1}, sm_X la partie lisse de 3c, S un
ensemble de premiers q ≡ ±1 (mod 8), A' = {x ∈ A : un q ∈ S divise f(x)},
E = {x ∈ [3, X] : aucun q ∈ S ne divise f(x)} (l'ensemble du crible de 3b).

1. certificat de la contradiction finale (celui que doit trouver `linarith`) : avec
   a = |A|, a' = |A'|, e = |E|, L = log X, Σ = Σ_{x ∈ A} sm_X(x) et D = 12 C + 12, la somme
   des inégalités
     (★)  X L − C X + Σ ≤ 2 L a,          Σ ≥ D a',          D (a − e) ≤ D a',
          (2L − D) a ≤ (2L − D) X/2,      D e ≤ D · 5X/12,
   membre de gauche moins membre de droite, vaut exactement X (identité vérifiée en des
   points aléatoires) : elles sont donc incompatibles avec X > 0 ;
2. exp(−2) ≤ 1/3, donc |E| ≤ X exp(−2 Σ 1/q) + Q ≤ X/3 + X/12 dès que Σ 1/q ≥ 1 et X ≥ 12Q ;
3. sur des données réelles (X ≤ 3000, S = premiers q ≡ ±1 (mod 8) de ]K, M]) : A ⊆ A' ∪ E, et
   sm_X(x) ≥ log q ≥ log K pour x ∈ A' et q ∈ S divisant f(x) (si X ≥ M) ;
4. HypDensite observée : 2 |A_X| > X pour tous les X testés au-delà d'un petit seuil (les
   paramètres de la preuve, D ≈ 1230 et X ≥ e^{D/2}, sont hors de portée du calcul).

Usage : python3 scripts/verifie_densite.py [--rapide]   (X ≤ 3000 par défaut, X ≤ 600 avec --rapide)
"""

import math
import random
import sys

LOG4 = math.log(4)
C_PSI = LOG4 + 4
C_SM = 1 + (7 * LOG4 + 34) + 4 * C_PSI + 2 * 3 * C_PSI   # constante de sum_sm_le (3c)
C_STAR = C_SM + 3                                         # constante de etoile (3c)


def crible(n):
    est_premier = bytearray([1]) * (n + 1)
    est_premier[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if est_premier[p]:
            est_premier[p * p :: p] = bytearray(len(est_premier[p * p :: p]))
    return est_premier


def facteurs_premiers(n, premiers):
    res = []
    for p in premiers:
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
    rapide = "--rapide" in sys.argv
    xmax = 600 if rapide else 3000

    # 1. certificat linéaire
    rng = random.Random(372)
    for _ in range(1000):
        X, L, C, Sg, a, a2, e = (rng.uniform(-50, 50) for _ in range(7))
        D = 12 * C + 12
        termes = [
            (X * L - C * X + Sg) - 2 * L * a,
            D * a2 - Sg,
            D * (a - e) - D * a2,
            (2 * L - D) * a - (2 * L - D) * (X / 2),
            D * e - D * (5 * X / 12),
        ]
        assert abs(sum(termes) - X) < 1e-7 * (1 + abs(X) + abs(C * X) + abs(D * e)), termes
    print("1. certificat : la somme des cinq inégalités vaut X (1000 points aléatoires)")

    # 2. exp(−2) ≤ 1/3 et 1/3 + 1/12 = 5/12
    assert math.exp(-2) <= 1 / 3 and 3 <= 2 + 1 <= math.exp(2)
    print(f"2. exp(−2) = {math.exp(-2):.4f} ≤ 1/3 ; |E| ≤ X/3 + X/12 = 5X/12 si X ≥ 12Q")

    # 3. données réelles
    est_premier = crible(xmax + 2)
    premiers = [p for p in range(2, xmax + 1) if est_premier[p]]
    pmax = {x: max(facteurs_premiers(x * x - 2, premiers)) for x in range(3, xmax + 1)}
    tests = 0
    for k, m in ((10, 60), (40, 300), (100, 600)):
        s = [q for q in range(k + 1, m + 1) if est_premier[q] and q % 8 in (1, 7)]
        div_s = {x: [q for q in s if (x * x - 2) % q == 0] for x in range(3, xmax + 1)}
        for X in range(max(m, 3), xmax + 1, 25):
            for x in range(3, X + 1):
                if pmax[x] <= X + 1:
                    continue                      # x ∉ A
                if not div_s[x]:
                    continue                      # x ∈ E (aucun q ∈ S ne divise f(x))
                # x ∈ A' : sm_X(x) = log f − log P(f), car P(f)² > X² ≥ f (exposant 1)
                sm = math.log(x * x - 2) - math.log(pmax[x])
                for q in div_s[x]:
                    assert q <= X + 1 and sm >= math.log(q) - 1e-9 and q > k
                tests += 1
    print(f"3. A ⊆ A' ∪ E et sm_X(x) ≥ log q > log K sur A' : {tests} couples (X, x) conformes")

    # 4. HypDensite observée
    seuil = None
    for X in range(3, xmax + 1):
        a = sum(1 for x in range(3, X + 1) if pmax[x] > X + 1)
        if 2 * a <= X:
            seuil = X
    d = 12 * C_STAR + 12
    print(f"4. 2|A_X| > X pour tous les X de {(seuil or 2) + 1} à {xmax} ; paramètres de la preuve : "
          f"C = {C_STAR:.1f}, D = {d:.0f}, X ≥ e^{{D/2}} ≈ 10^{d / 2 / math.log(10):.0f}")
    print("OK")


if __name__ == "__main__":
    main()
