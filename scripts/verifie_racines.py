#!/usr/bin/env python3
"""Vérification numérique de l'étape 3a : racines de x² ≡ 2 modulo p^j.

Teste, avant formalisation, les énoncés de `lean/Erdos372/Racines.lean`, avec
N_X(d) = #{x ∈ [3, X] : d ∣ x² − 2}, χ = χ₈ et Λ la fonction de von Mangoldt :

1. pour x ≥ 2 : 4 ∤ x² − 2, et x² − 2 est pair si et seulement si x est pair ;
2. tout premier impair p qui divise x² − 2 vérifie p ≡ ±1 (mod 8), donc χ(p) = 1
   (test complet modulo p pour p ≤ M, et par factorisation pour x ≤ X_max) ;
3. si p est un premier impair et si p^j divise x² − 2 et y² − 2, alors x ≡ y ou x ≡ −y
   (mod p^j) : les racines de r² ≡ 2 dans [0, p^j) sont au plus deux, opposées
   (test complet pour p^j ≤ M) ;
4. N_X(d) ≤ 2 (⌊X/d⌋ + 1) pour toute puissance de premier d, avec N_X(2) ≤ ⌊X/2⌋ + 1 et
   N_X(2^j) = 0 pour j ≥ 2 ; en particulier N_X(d) ≤ 2 si d > X ;
5. majoration locale : Λ(d) N_X(d) ≤ (1 + χ(d)) Λ(d) (X/d + 1) pour tout d ≥ 1 ;
6. si q ≡ ±1 (mod 8) est premier, r² ≡ 2 (mod q) a exactement deux solutions dans [0, q),
   donc au plus q − 2 résidus ne sont pas des racines (sert au crible, étape 3b).

Les énoncés 4 et 5 sont testés pour tous les X ≤ X_max et toutes les puissances de premiers d
(seules les valeurs de d qui divisent un x² − 2 avec x ≤ X peuvent mettre l'inégalité en
défaut, et le membre de droite croît avec X : il suffit de tester d quand N_X(d) augmente).

Usage : python3 scripts/verifie_racines.py [--rapide]
  (X_max = 10⁴ et M = 2·10⁴ par défaut ; X_max = 2000 et M = 4000 avec --rapide, pour la CI)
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


def premiers_jusqua(n):
    crible = bytearray([1]) * (n + 1)
    crible[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if crible[p]:
            crible[p * p :: p] = bytearray(len(crible[p * p :: p]))
    return [p for p in range(n + 1) if crible[p]]


def factorise(n, premiers):
    """Liste des (p, v_p(n)) ; `premiers` doit contenir tous les premiers ≤ √n."""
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


def racines_mod(m):
    return [r for r in range(m) if (r * r - 2) % m == 0]


def main():
    rapide = "--rapide" in sys.argv
    xmax = 2000 if rapide else 10**4
    M = 4000 if rapide else 2 * 10**4
    premiers = premiers_jusqua(max(xmax, M))

    # 1. 4 ∤ x² − 2 ; parité.
    for x in range(2, xmax + 1):
        f = x * x - 2
        assert f % 4 != 0, x
        assert (f % 2 == 0) == (x % 2 == 0), x
    print(f"1. 4 ∤ x² − 2 et parité : conforme pour 2 ≤ x ≤ {xmax}")

    # 2, 3, 6 : tests complets modulo p^j.
    nb_mod, nb_q = 0, 0
    for p in premiers:
        if p == 2 or p > M:
            continue
        m = p
        while m <= M:
            rac = racines_mod(m)
            if chi(p) != 1:
                # 2. aucune racine modulo p (donc modulo p^j) si p ≡ ±3 (mod 8)
                assert not rac, (p, m)
            # 3. au plus deux racines, opposées
            assert len(rac) <= 2, (m, rac)
            if len(rac) == 2:
                assert (rac[0] + rac[1]) % m == 0, (m, rac)
            if m == p and chi(p) == 1:
                # 6. exactement deux racines modulo q ≡ ±1 (mod 8)
                assert len(rac) == 2, (p, rac)
                nb_q += 1
            nb_mod += 1
            m *= p
    print(f"2, 3. racines modulo p^j (p impair, p^j ≤ {M}) : {nb_mod} modules conformes")
    print(f"6. deux racines modulo q ≡ ±1 (mod 8) : {nb_q} premiers q ≤ {M} conformes")

    # 4, 5 : comptages N_X(d) pour tous les X ≤ xmax.
    N = {}            # N[d] = N_X(d) pour le X courant, d puissance de premier
    base = {}         # base[d] = p
    nb_tests, marge_min = 0, math.inf
    for X in range(3, xmax + 1):
        x = X        # on ajoute x = X à [3, X − 1]
        for p, v in factorise(x * x - 2, premiers):
            # 2. par factorisation
            assert p == 2 or chi(p) == 1, (x, p)
            if p == 2:
                assert v == 1, x
            d = 1
            for _ in range(v):
                d *= p
                N[d] = N.get(d, 0) + 1
                base[d] = p
                n = N[d]
                # 4. N_X(d) ≤ 2 (⌊X/d⌋ + 1) ; N_X(2) ≤ ⌊X/2⌋ + 1
                assert n <= 2 * (X // d + 1), (X, d, n)
                if d == 2:
                    assert n <= X // 2 + 1, (X, n)
                if d > X:
                    assert n <= 2, (X, d, n)
                # 5. Λ(d) N_X(d) ≤ (1 + χ(d)) Λ(d) (X/d + 1)
                lam = math.log(p)
                gauche = lam * n
                droite = (1 + chi(d)) * lam * (X / d + 1)
                assert gauche <= droite + 1e-9, (X, d, n)
                marge_min = min(marge_min, droite - gauche)
                nb_tests += 1
    assert all(d % 4 != 0 for d in N), "N_X(2^j) = 0 pour j ≥ 2"
    print(f"4, 5. comptages et majoration locale : {nb_tests} tests conformes "
          f"(X ≤ {xmax}, {len(N)} puissances de premiers d), marge minimale {marge_min:.3f}")
    print("OK")


if __name__ == "__main__":
    main()
