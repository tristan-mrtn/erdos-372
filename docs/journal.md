# Journal de recherche

## 2026-12-07
- Choix du problème #372 après élimination de #396 (très travaillé, obstacle documenté) et #385/#430 (résultat presque partout déjà prouvé en Lean, calculs jusqu à 10^12).
- Vérification numérique de la construction de Kim : 5005 paires conformes (k = 4).
- Projet Lean compilé localement (Lean 4.33.1, formal-conjectures 599cfdf, Mathlib v4.33.1). Ajout d'une CI et d'un contrôle automatique des axiomes.
- Lemme 6 de Kim prouvé en Lean (`lean/Erdos372/Lemme6.lean`), sans `sorry`, axiomes standard uniquement. Construction : itérer `s ↦ {P} ∪ {a + P}` depuis `∅`. Prochaine étape : lemme 8 (identités et inégalités pour r grand).
