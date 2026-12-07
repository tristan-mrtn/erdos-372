# État de l'art (vérifié le 7 décembre 2026)

## Statut
- Base communautaire teorth/erdosproblems (mise à jour le 6 déc. 2026) : `informal_status: proved`, `formal_status: unformalized`. Aucune preuve Lean reconnue.
- formal-conjectures (commit 599cfdf, 7 déc. 2026) : `@[category research solved]`, preuve en `sorry`.
- Risque : une recherche de code GitHub renvoie des fichiers nommés `proofs/Erdos372.erdos_372.lean` dans des dépôts dont le nom n'est pas visible depuis notre session. À vérifier à la main avant toute annonce.

## Références
- **Erdős, Pomerance (1978)**, *On the largest prime factors of n and n+1*, Aequationes Math. 17, 311-321. Posent la question ; prouvent le motif croissant avec n = p^(2^m) − 1.
- **Balog (2001)** : infinité de solutions, au moins de l'ordre de √x jusqu'à x, avec n de la forme m² − 2 (méthodes de crible).
- **Tao, Teräväinen (2019)**, *Value patterns of multiplicative functions and related sequences*, arXiv:1904.05096 : résultats de densité positive.
- **Kim (2020)**, *Two remarks on the largest prime factors of n and n+1*, J. Integer Sequences 23. Preuve alternative d'une demi-page qui repose sur le théorème de Maynard-Tao (Polymath8b) : parmi 50 formes linéaires admissibles, deux sont premières pour une infinité de r.

## La preuve de Kim (base de la piste A)
1. **Lemme 6** : une suite a_1 < … < a_k avec (a_j − a_i) | a_i pour tout i < j. Construction : {1, 2}, puis S ↦ {P} ∪ {P + a : a ∈ S} avec P le produit de S. Exemple : {1,2} → {2,3,4} → {24,26,27,28}.
2. **M** = ppcm des a_j/(a_j − a_i) + 1. Formes : a_i·M·r + 1 (admissibles : r = 0 donne 1 partout).
3. **Lemme 8** : si p = a_i·M·r + 1 et q = a_j·M·r + 1 sont premiers, posons c = a_j/(a_j − a_i). Alors n = (c − 1)·q et n + 1 = c·p, donc P(n) = q > P(n+1) = p pour r grand. De plus (c + 1) | n + 2, donc P(n+2) ≤ (n+2)/(c+1) < p.
4. **Maynard-Tao** : une infinité de r avec deux formes premières, d'où une infinité de n.

Vérification numérique : `scripts/verifie_kim.py` (k = 4, r < 20 000 : 5005 paires, toutes conformes).

## Hypothèse de la piste A : d'où elle vient

`HypMaynard` : il existe k tel que, pour tous entiers 0 < a_1 < … < a_k, une infinité de r rendent premières au moins deux des formes a_i·r + 1.

### Source retenue : Maynard (2016), théorème 3.1
J. Maynard, *Dense clusters of primes in subsets*, Compositio Math. 152 (2016), 1517-1554 ; arXiv:1405.2593 (v2, 16 déc. 2014). Lu le 7 déc. 2026 (version arXiv).

- **Cadre** (introduction) : un ensemble L = {L_1, …, L_k} de fonctions linéaires **distinctes** L_i(n) = a_i·n + b_i à coefficients entiers positifs ; L est *admissible* si, pour tout premier p, il existe n_p tel que p ne divise pas le produit des L_i(n_p). **Les pentes a_i peuvent être différentes.**
- **Théorème 3.1** (section 3), en substance : soient α > 0 et 0 < θ < 1, A un ensemble d'entiers, P un ensemble de premiers, L admissible de taille k, avec 1 ≤ a_i, b_i ≤ x^α, k ≤ (log x)^α et 1 ≤ B ≤ x^α. Il existe une constante C = C(α, θ) telle que, si k ≥ C, si l'hypothèse 1 (bonne répartition de A et des premiers de L(A) dans les progressions arithmétiques de module ≤ x^θ) est vérifiée, et si une condition de densité est vraie avec un paramètre δ > (log k)^(−1), alors le nombre de n ∈ A(x) tels qu'au moins C^(−1)·δ·log k des L_i(n) sont dans P est ≫ #A(x) / ((log x)^k·exp(Ck)).

### Déduction de `HypMaynard` (à faire valider par un humain compétent)
1. Prendre A = tous les entiers, P = tous les premiers, B = 1, α = 1, θ = 1/3.
2. Les conditions (i) et (iii) de l'hypothèse 1 sont immédiates pour A = tous les entiers. La condition (ii) porte sur les premiers ≡ b (mod a) ; pour des a_i fixés, elle découle du théorème de Bombieri-Vinogradov. **C'est l'étape à faire vérifier.**
3. Pour L(n) = a·n + 1 avec a fixé, le théorème des nombres premiers dans les progressions donne une condition de densité avec δ = 1/2 pour x assez grand, quelles que soient les formes.
4. Choisir k_0 ≥ C avec C^(−1)·(1/2)·log k_0 ≥ 2 (donc δ > (log k_0)^(−1)). Ce k_0 ne dépend que de C, pas des a_i. Pour tous 0 < a_1 < … < a_{k_0}, les formes a_i·r + 1 sont distinctes, à coefficients positifs et admissibles (r = 0 donne 1 partout). Quand x → ∞, toutes les conditions de taille sont vérifiées et la borne inférieure tend vers l'infini : une infinité de r ont au moins deux formes premières.

### Pourquoi pas k = 50 (Polymath8b, cité par Kim)
D.H.J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, arXiv:1407.4897. DHL[50,2] y est démontré sans condition, mais pour des translatés n + h_i, c'est-à-dire des formes de **même pente**. Nous n'avons pas trouvé dans la version arXiv v4 la remarque qui l'étendrait à des pentes différentes, comme le fait Kim. D'où le choix de « il existe k » (#4), qui ne dépend pas de ce point.
