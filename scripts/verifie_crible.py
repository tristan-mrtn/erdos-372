#!/usr/bin/env python3
"""Vérification numérique de l'étape 3b : crible fini par le lemme chinois.

Teste, avant formalisation, les énoncés de `lean/Erdos372/Crible.lean`. Pour un ensemble fini S
de premiers q ≡ ±1 (mod 8), avec Q = ∏_{q ∈ S} q :

1. bons résidus : #{r ∈ [0, Q) : r² ≢ 2 (mod q) pour tout q ∈ S} ≤ ∏_{q ∈ S} (q − 2)
   (égalité attendue : deux racines modulo chaque q, lemme chinois) ;
2. crible : #{x ∈ [3, X] : aucun q ∈ S ne divise x² − 2} ≤ (⌊X/Q⌋ + 1) ∏ (q − 2) ;
3. version réelle : (⌊X/Q⌋ + 1) ∏ (q − 2) ≤ X ∏ (1 − 2/q) + Q ;
4. ∏ (1 − 2/q) ≤ exp(−2 Σ 1/q).

Les ensembles S testés : tous les sous-ensembles d'au plus 3 éléments parmi les premiers
q ≡ ±1 (mod 8) jusqu'à 100 avec Q ≤ 3·10⁴ (au plus 2 éléments, q ≤ 50 et Q ≤ 2·10⁴ avec
--rapide), et tous les X de 3 à 4Q.

Usage : python3 scripts/verifie_crible.py [--rapide]
"""

import itertools
import math
import sys


def premiers_q(n):
    """Premiers q ≤ n avec q ≡ ±1 (mod 8)."""
    crible = bytearray([1]) * (n + 1)
    crible[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if crible[p]:
            crible[p * p :: p] = bytearray(len(crible[p * p :: p]))
    return [p for p in range(n + 1) if crible[p] and p % 8 in (1, 7)]


def bons_residus(S, Q):
    return [r for r in range(Q) if all((r * r - 2) % q != 0 for q in S)]


def comptes_crible(S, Xmax):
    """c[X] = #{x ∈ [3, X] : aucun q ∈ S ne divise x² − 2}, pour 0 ≤ X ≤ Xmax."""
    racine = {q: [(r * r - 2) % q == 0 for r in range(q)] for q in S}
    c = [0] * (Xmax + 1)
    for x in range(1, Xmax + 1):
        bon = x >= 3 and not any(racine[q][x % q] for q in S)
        c[x] = c[x - 1] + bon
    return c


def main():
    rapide = "--rapide" in sys.argv
    qmax = 50 if rapide else 100
    taille_max = 2 if rapide else 3
    Qmax = 2 * 10**4 if rapide else 3 * 10**4
    qs = premiers_q(qmax)
    ensembles = []
    for k in range(0, taille_max + 1):
        for S in itertools.combinations(qs, k):
            if math.prod(S) <= Qmax:
                ensembles.append(S)
    # un ensemble plus long de premiers q ≡ ±1 (mod 8)
    ensembles.append(tuple(qs[:3]))

    nb_tests, marge_min = 0, math.inf
    for S in ensembles:
        Q = math.prod(S)
        P2 = math.prod(q - 2 for q in S)
        bons = bons_residus(S, Q)
        assert len(bons) <= P2, (S, len(bons), P2)       # 1.
        assert len(bons) == P2, (S, len(bons), P2)       # égalité (non utilisée)
        prod_reel = math.prod(1 - 2 / q for q in S)
        assert prod_reel <= math.exp(-2 * sum(1 / q for q in S)) + 1e-15, S   # 4.
        c = comptes_crible(S, 4 * Q + 3)
        for X in range(3, 4 * Q + 4):
            n = c[X]
            borne_nat = (X // Q + 1) * P2
            assert n <= borne_nat, (S, X, n, borne_nat)                   # 2.
            borne_reel = X * prod_reel + Q
            assert borne_nat <= borne_reel + 1e-9, (S, X, borne_nat, borne_reel)   # 3.
            marge_min = min(marge_min, borne_nat - n)
            nb_tests += 1
    print(f"1, 4. bons résidus = ∏ (q − 2) et ∏ (1 − 2/q) ≤ exp(−2 Σ 1/q) : "
          f"{len(ensembles)} ensembles S conformes (q ≤ {qmax}, Q ≤ {Qmax})")
    print(f"2, 3. crible et version réelle : {nb_tests} couples (S, X) conformes, "
          f"marge minimale {marge_min}")
    print("OK")


if __name__ == "__main__":
    main()
