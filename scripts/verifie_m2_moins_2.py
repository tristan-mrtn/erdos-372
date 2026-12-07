"""Piste B : vérification numérique de la preuve élémentaire proposée par Fable au tour 1
(lot msgbatch_01WVAqFMQ3z7Etdihiz7tfe1, réponses t1, t2, t4 et t5 dans fable/resultats/).

Famille : n = x² − 2, n + 1 = (x − 1)(x + 1), n + 2 = x² (la famille de Balog, 2001).
Idée commune aux quatre réponses :
  - A : les x de [3, X] tels que x² − 2 a un facteur premier > X + 1 ; alors P(n) > P(n + 1) ;
  - M : les « pics » x, avec P(x) > P(x − 1) et P(x) > P(x + 1) ; hors de M, P(n + 1) > P(n + 2) ;
  - deux pics ne sont jamais voisins, donc |M| <= X/2 ; Tchebychev donne |A| >= (1/2 − o(1))X ;
  - un argument de plus (cofacteurs bornés rares : t1, t5 ; second moment de Turán : t2, t4)
    donne |A| > X/2, donc A \\ M n'est pas vide.

Le script échoue (AssertionError) si une affirmation exacte est contredite. Les grandeurs
asymptotiques (densités, constantes) sont affichées pour lecture : un calcul fini ne prouve
pas une affirmation asymptotique, il peut seulement la rendre crédible ou la démentir.

Usage : python3 scripts/verifie_m2_moins_2.py [--rapide]   (sans dépendance externe)
"""
import math
import sys

RAPIDE = "--rapide" in sys.argv
X_MAX = 100_000 if RAPIDE else 1_000_000
TAILLES = [10**3, 10**4, 10**5] + ([] if RAPIDE else [10**6])
Y_MERTENS = [10**3, 10**4, 10**5, 10**6] + ([] if RAPIDE else [10**7])


def premiers_jusqua(n):
    """Liste des nombres premiers <= n (crible d'Ératosthène)."""
    est = bytearray([1]) * (n + 1)
    est[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if est[p]:
            est[p * p::p] = bytearray(len(range(p * p, n + 1, p)))
    return [p for p in range(n + 1) if est[p]]


def plus_grand_facteur_jusqua(n, premiers):
    """P(m) pour 0 <= m <= n, avec P(0) = 0 et P(1) = 1 (comme Nat.maxPrimeFac)."""
    P = list(range(n + 1))
    P[0], P[1] = 0, 1
    for p in premiers:
        if p > n:
            break
        P[p::p] = [p] * len(range(p, n + 1, p))
    return P


def racines_de_2(p):
    """Les r de [0, p) avec r² ≡ 2 (mod p), pour p premier (Tonelli-Shanks)."""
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


def plus_grand_facteur_entier(n):
    """P(n) par divisions successives (pour de petits n)."""
    if n < 2:
        return n
    grand, d = 1, 2
    while d * d <= n:
        while n % d == 0:
            grand, n = d, n // d
        d += 1
    return max(grand, n) if n > 1 else grand


# ---------------------------------------------------------------------------------------
premiers = premiers_jusqua(max(X_MAX + 1, 1000))
P = plus_grand_facteur_jusqua(X_MAX + 1, premiers)

# Crible de x² − 2 par les premiers <= X_MAX + 1 : seuls 2 et les p ≡ ±1 (mod 8) divisent.
reste = [x * x - 2 for x in range(X_MAX + 1)]
grand_petit = [1] * (X_MAX + 1)          # plus grand premier <= X_MAX + 1 divisant x² − 2
for p in premiers:
    if p > X_MAX + 1:
        break
    for r in racines_de_2(p):
        for x in range(r, X_MAX + 1, p):
            if x < 2:
                continue
            v = reste[x]
            while v % p == 0:
                v //= p
            reste[x] = v
            grand_petit[x] = p
for x in range(2, X_MAX + 1):
    # Ce qui reste n'a que des facteurs > X_MAX + 1 et vaut moins que (X_MAX + 1)² : 1 ou un premier.
    assert reste[x] == 1 or reste[x] > X_MAX + 1, x
PF = [0, 0] + [reste[x] if reste[x] > 1 else grand_petit[x] for x in range(2, X_MAX + 1)]  # P(x² − 2)
# Contrôle du crible contre une factorisation directe.
for x in list(range(2, 3000)) + list(range(X_MAX - 200, X_MAX + 1)):
    assert PF[x] == plus_grand_facteur_entier(x * x - 2), x
print(f"Crible de x² − 2 jusqu'à x = {X_MAX} : fait, contrôlé par factorisation directe sur 3 200 valeurs.")

# 1. Petits cas cités dans les réponses (t1, t2, t4, t5).
sols_20 = [x for x in range(3, 21) if PF[x] > max(P[x - 1], P[x + 1]) > P[x]]
assert sols_20 == [4, 6, 8, 9, 12, 14, 15, 16, 18, 20], sols_20
assert [x * x - 2 for x in sols_20[:9]] == [14, 34, 62, 79, 142, 194, 223, 254, 322]
A_20 = [x for x in range(3, 21) if PF[x] > 21]
M_20 = [x for x in range(3, 21) if P[x] > P[x - 1] and P[x] > P[x + 1]]
assert len(A_20) == 13 and M_20 == [3, 5, 7, 11, 13, 17, 19], (A_20, M_20)
print("1. Petits cas : solutions x <= 20, |A| = 13 et M = {3, 5, 7, 11, 13, 17, 19} pour X = 20 (t1) : conformes.")

# 2. Racines de s² ≡ 2 modulo p^j (t2, t4) : 2 si p ≡ ±1 (mod 8), 0 si p ≡ ±3 (mod 8), aucune mod 4.
for p, jmax in [(p, 1) for p in premiers if p < 1000] + [(p, 2) for p in premiers if p < 100] + \
        [(p, 3) for p in premiers if p < 40]:
    q = p ** jmax
    n_racines = sum(1 for s in range(q) if (s * s - 2) % q == 0)
    attendu = (1 if jmax == 1 else 0) if p == 2 else (2 if p % 8 in (1, 7) else 0)
    assert n_racines == attendu, (p, jmax, n_racines)
print("2. Racines de s² ≡ 2 mod p^j (p < 1000, j = 1 ; p < 100, j = 2 ; p < 40, j = 3) : conformes.")

# 3. Pics : jamais deux voisins (affirmation exacte) ; densité affichée.
pic = [False] * (X_MAX + 1)
for x in range(3, X_MAX + 1):
    pic[x] = P[x] > P[x - 1] and P[x] > P[x + 1]
assert not any(pic[x] and pic[x + 1] for x in range(3, X_MAX)), "deux pics voisins"
print("3. Aucun couple de pics voisins jusqu'à", X_MAX)

# 4. Lemme clé (exact) : x ∈ A et x non pic  =>  n = x² − 2 est une solution.
echecs = [x for x in range(3, X_MAX + 1)
          if PF[x] > X_MAX + 1 and not pic[x] and not (PF[x] > max(P[x - 1], P[x + 1]) > P[x])]
assert not echecs, echecs[:10]
print("4. Tout x de A hors des pics donne une solution (x <= X_MAX) : aucun échec.")

# 5. Densités et constantes, pour chaque X.
print("\n5. Densités (A : facteur premier de x² − 2 > X + 1 ; M : pics ; motif : solutions)")
print(f"   {'X':>8} {'|A|/X':>7} {'|M|/X':>7} {'|A∖M|/X':>8} {'motif/X':>8}"
      f" {'Étape1':>7} {'Tcheb.':>7} {'s≤10':>6} {'s≤100':>6} {'s≤1000':>7}")
for X in TAILLES:
    A = [x for x in range(3, X + 1) if PF[x] > X + 1]
    dans_A = set(A)
    nM = sum(1 for x in range(3, X + 1) if pic[x])
    nAM = sum(1 for x in A if not pic[x])
    nsol = sum(1 for x in range(3, X + 1) if PF[x] > max(P[x - 1], P[x + 1]) > P[x])
    # Étape 1 (t1, t2, t4, t5) : (Σ log s_x − X log X)/X doit rester bornée.
    log_s = sum(math.log(x * x - 2) - (math.log(PF[x]) if x in dans_A else 0.0) for x in range(3, X + 1))
    etape1 = (log_s - X * math.log(X)) / X
    # Budget de Tchebychev (t5, L3) : (X log X − Σ_A log p_x)/X doit rester bornée.
    tcheb = (X * math.log(X) - sum(math.log(PF[x]) for x in A)) / X
    # Étape 3 (t1) : les x de A à cofacteur borné deviennent rares.
    cof = [(x * x - 2) // PF[x] for x in A]
    rares = [sum(1 for s in cof if s <= K) / X for K in (10, 100, 1000)]
    print(f"   {X:>8} {len(A)/X:7.4f} {nM/X:7.4f} {nAM/X:8.4f} {nsol/X:8.4f}"
          f" {etape1:7.3f} {tcheb:7.3f} {rares[0]:6.3f} {rares[1]:6.3f} {rares[2]:7.3f}")
    assert len(A) > X / 2 and nAM > 0 and nsol >= nAM

# 6. Second moment de Turán (t2, t4) avec ε = 1/100 : |E|/X <= 1/μ et variance <= μX + petit.
print("\n6. Turán (t2, t4) : premiers q ≡ ±1 (mod 8) dans (X^0,01, X^(1/3)]")
for X in TAILLES:
    Q = [q for q in premiers if X ** 0.01 < q <= X ** (1 / 3) and q % 8 in (1, 7)]
    mu = sum(2 / q for q in Q)
    omega = [0] * (X + 1)
    for q in Q:
        for r in racines_de_2(q):
            for x in range(r, X + 1, q):
                omega[x] += 1
    xs = range(2, X + 1)
    sans = sum(1 for x in xs if omega[x] == 0)
    variance = sum((omega[x] - mu) ** 2 for x in xs)
    print(f"   X = {X:>8} : μ = {mu:5.3f}, |E|/X = {sans / X:6.4f} (borne 1/μ = {1 / mu:6.4f}),"
          f" Σ(ω − μ)²/(μX) = {variance / (mu * X):6.4f}")
    assert sans / X <= 1 / mu

# 7. Mertens pour p ≡ ±1 (mod 8) (lemme M de t4, lemme 2 de t2) : R(y) − ½ log y bornée.
print("\n7. Mertens mod 8 : R(y) = Σ_{p <= y, p ≡ ±1 (8)} log p / p")
premiers_m = premiers_jusqua(max(Y_MERTENS))
valeurs = []
for y in Y_MERTENS:
    R = sum(math.log(p) / p for p in premiers_m if p <= y and p % 8 in (1, 7))
    valeurs.append(R - 0.5 * math.log(y))
    print(f"   y = {y:>9} : R(y) − ½ log y = {valeurs[-1]: .4f}")
assert max(valeurs) - min(valeurs) < 0.5

# 8. Cohérence avec les familles p^K (t1, §5.6) : échecs K = 16, 22, 26 pour p = 2.
for k, a, b in [(15, 151, 257), (21, 337, 683), (25, 1801, 8191)]:
    assert plus_grand_facteur_entier(2**k - 1) == a and plus_grand_facteur_entier(2**(k + 1) - 1) == b
print("\n8. P(2^15 − 1) = 151 < 257, P(2^21 − 1) = 337 < 683, P(2^25 − 1) = 1801 < 8191 : conformes.")
print("\nOK : toutes les affirmations exactes sont vérifiées.")
