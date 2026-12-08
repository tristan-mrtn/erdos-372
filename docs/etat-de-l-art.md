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
- **Maynard (2016)**, *Dense clusters of primes in subsets*, Compositio Math. 152, 1517-1554 (arXiv:1405.2593). Its theorem 3.1 allows linear forms with different slopes; it was the basis of the conditional proof of Track A (#3 to #6, removed in cleanup PR 1). Kim cites D.H.J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes* (arXiv:1407.4897), where DHL[50,2] is proved for translates n + h_i only.
