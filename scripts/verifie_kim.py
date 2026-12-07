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

def etape(s):
    """Copie exacte de `Erdos372Projet.etape` (lean/Erdos372/Lemme6.lean)."""
    p = prod(s)  # prod([]) = 1, comme le produit vide en Lean
    return {p} | {a + p for a in s}

def diff_divise(s):
    return all(x % (y - x) == 0 for x in s for y in s if x < y)

s = set()
for k in range(1, 8):
    s = etape(s)
    assert len(s) == k and min(s) > 0 and diff_divise(s), k
    if k <= 4:
        print(f"Lemme 6, k={k} :", sorted(s))
print("Lemme 6 : construction vérifiée pour k = 1..7")

a = suite(4)
M = lcm(*[a[j] // (a[j] - a[i]) + 1 for i in range(len(a)) for j in range(i + 1, len(a))])
print("a =", a, " M =", M)
trouves = 0
echecs = 0
for r in range(1, 20000):
    formes = [ai * M * r + 1 for ai in a]
    premiers = [i for i, f in enumerate(formes) if isprime(f)]
    for x in range(len(premiers)):
        for y in range(x + 1, len(premiers)):
            i, j = premiers[x], premiers[y]
            n = a[i] // (a[j] - a[i]) * formes[j]
            ok = P(n) > P(n + 1) > P(n + 2)
            trouves += 1
            echecs += not ok
            if not ok or trouves <= 3:
                print(f"r={r} (i,j)=({i},{j}) n={n} P={P(n)},{P(n+1)},{P(n+2)} ok={ok}")
print("paires testées :", trouves, "| échecs :", echecs)
assert echecs == 0, "la construction de Kim échoue sur au moins un cas"

# --- Lemme 8 et assemblage, avec exactement les définitions de la preuve Lean ---
# M = ∏_{x ∈ s} ∏_{y ∈ s} (y / (y - x) + 1) avec la soustraction et la division de ℕ :
# si y ≤ x, alors y - x = 0, y / 0 = 0 et le facteur vaut 1.
def sub_nat(a, b):
    return max(a - b, 0)

def div_nat(a, b):
    return 0 if b == 0 else a // b

s4 = sorted(etape(etape(etape(etape(set())))))
M_lean = prod(div_nat(y, sub_nat(y, x)) + 1 for x in s4 for y in s4)
borne = max(s4)
print("Assemblage : s =", s4, " M =", M_lean)
cas = 0
for r in range(borne + 1, borne + 3000):
    for x in s4:
        for y in s4:
            if x >= y:
                continue
            p, q = x * M_lean * r + 1, y * M_lean * r + 1
            if not (isprime(p) and isprime(q)):
                continue
            d = y - x
            n = (x // d) * q
            assert n + 1 == (y // d) * p
            assert P(n) == q and P(n + 1) == p and P(n + 2) < p and r <= n, (x, y, r)
            cas += 1
print("Assemblage : cas testés :", cas, "(tous conformes)")
assert cas > 0
