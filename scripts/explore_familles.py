"""Piste B, exploration numérique : fréquence du motif P(n) > P(n+1) > P(n+2)
dans tous les entiers et dans des familles explicites.

Usage : python3 scripts/explore_familles.py [--rapide]
"""
import signal
import sys
from collections import Counter

from sympy import factorint, primerange

RAPIDE = "--rapide" in sys.argv
N = 200_000 if RAPIDE else 2_000_000


def tamis_plus_grand_facteur(n_max):
    """P(m) pour 0 <= m <= n_max (P(0) = 0, P(1) = 1, comme Nat.maxPrimeFac)."""
    P = list(range(n_max + 1))
    P[0], P[1] = 0, 1
    for p in primerange(2, n_max + 1):
        P[p::p] = [p] * len(range(p, n_max + 1, p))
    return P


P = tamis_plus_grand_facteur(N + 3)


def motif(a, b, c):
    """Ordre relatif de (a, b, c) sous forme de chaîne, par ex. '>>' pour a > b > c."""
    s1 = ">" if a > b else ("<" if a < b else "=")
    s2 = ">" if b > c else ("<" if b < c else "=")
    return s1 + s2


# 1. Tous les entiers n <= N
compte = Counter(motif(P[n], P[n + 1], P[n + 2]) for n in range(2, N + 1))
total = sum(compte.values())
print(f"1. Tous les n de 2 à {N} :")
for m in ["<<", "<>", "><", ">>"]:
    print(f"   motif {m} : {compte[m] / total:.4f}")
print(f"   (le motif cherché est '>>' : {compte['>>']} valeurs)")


# 2. Famille (n, n+1, n+2) = (m^2 - 1, m^2, m^2 + 1). Ce n'est pas celle de Balog, qui est
#    n = m^2 - 2 (voir docs/journal.md et scripts/verifie_m2_moins_2.py).
def P_grand(x, delai=5):
    """Plus grand facteur premier par sympy, avec délai maximal (None si dépassé)."""
    def stop(*_):
        raise TimeoutError
    signal.signal(signal.SIGALRM, stop)
    signal.alarm(delai)
    try:
        return max(factorint(x)) if x > 1 else 1
    except TimeoutError:
        return None
    finally:
        signal.alarm(0)


M2 = 20_000 if RAPIDE else 100_000
ok = 0
for m in range(2, M2 + 1):
    p_moins = max(P[m - 1], P[m + 1])  # P(m^2 - 1) = max(P(m-1), P(m+1))
    p_carre = P[m]                     # P(m^2) = P(m)
    if p_moins > p_carre and p_carre > P_grand(m * m + 1):
        ok += 1
print(f"2. Famille m^2 - 1, m^2, m^2 + 1 (m <= {M2}) : motif '>>' pour {ok / (M2 - 1):.4f} des m")

# 3. Familles de puissances : (n, n+1, n+2) = (p^K - 2, p^K - 1, p^K)
print("3. Familles p^K - 2, p^K - 1, p^K (motif '>>' ssi P(p^K - 2) > P(p^K - 1) > p) :")
K_MAX = 30 if RAPIDE else 45
for p in [2, 3, 5, 7]:
    bons, inconnus = [], []
    for K in range(2, K_MAX + 1):
        a, b = P_grand(p**K - 2), P_grand(p**K - 1)
        if a is None or b is None:
            inconnus.append(K)
        elif a > b > p:
            bons.append(K)
    print(f"   p = {p} : K <= {K_MAX} qui marchent : {bons}" + (f" ; non factorisés : {inconnus}" if inconnus else ""))
