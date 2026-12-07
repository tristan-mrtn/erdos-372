"""Vérification numérique de la construction de Kim (JIS 2020) pour Erdős #372.

Pour une suite a_1 < ... < a_k avec (a_j - a_i) | a_i pour tout i < j,
si p = a_i*M*r + 1 et q = a_j*M*r + 1 sont premiers, alors
n = (a_i/(a_j-a_i)) * q vérifie P(n) > P(n+1) > P(n+2) pour r assez grand.
"""
from math import lcm, prod
from sympy import isprime, factorint

def P(n):
    return max(factorint(n)) if n > 1 else 1

def suite(k):
    """Lemme 6 : {1,2} puis S -> {P} ∪ {P + a : a ∈ S}, avec P = produit de S."""
    s = [1, 2]
    while len(s) < k:
        p = prod(s)
        s = [p] + [p + a for a in s]
    s = sorted(s)[:k]
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            assert s[i] % (s[j] - s[i]) == 0
    return s

a = suite(4)
M = lcm(*[a[j] // (a[j] - a[i]) + 1 for i in range(len(a)) for j in range(i + 1, len(a))])
print("a =", a, " M =", M)
trouves = 0
for r in range(1, 20000):
    formes = [ai * M * r + 1 for ai in a]
    premiers = [i for i, f in enumerate(formes) if isprime(f)]
    for x in range(len(premiers)):
        for y in range(x + 1, len(premiers)):
            i, j = premiers[x], premiers[y]
            n = a[i] // (a[j] - a[i]) * formes[j]
            ok = P(n) > P(n + 1) > P(n + 2)
            trouves += 1
            if not ok or trouves <= 3:
                print(f"r={r} (i,j)=({i},{j}) n={n} P={P(n)},{P(n+1)},{P(n+2)} ok={ok}")
print("paires testées :", trouves)
