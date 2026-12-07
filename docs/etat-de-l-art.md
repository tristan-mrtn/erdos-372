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
