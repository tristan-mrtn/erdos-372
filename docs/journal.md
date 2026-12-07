# Journal de recherche

## 2026-12-07
- Choix du problème #372 après élimination de #396 (très travaillé, obstacle documenté) et #385/#430 (résultat presque partout déjà prouvé en Lean, calculs jusqu à 10^12).
- Vérification numérique de la construction de Kim : 5005 paires conformes (k = 4).
- Projet Lean compilé localement (Lean 4.33.1, formal-conjectures 599cfdf, Mathlib v4.33.1). Ajout d'une CI et d'un contrôle automatique des axiomes.
- Lemme 6 de Kim prouvé en Lean (`lean/Erdos372/Lemme6.lean`), sans `sorry`, axiomes standard uniquement. Construction : itérer `s ↦ {P} ∪ {a + P}` depuis `∅`. Prochaine étape : lemme 8 (identités et inégalités pour r grand).
- Lemme 8 prouvé en Lean (`Lemme8.lean`) : avec d = y − x, x = d·u et M = (u+2)·K, on a n = u·q, n + 1 = (u+1)·p et n + 2 = (u+2)·t, puis on conclut avec `maxPrimeFac_mul` et `maxPrimeFac_le`. Testé avant : 497 cas avec exactement les définitions Lean (M en produit, soustraction et division de ℕ), tous conformes.
- Assemblage fait (`Conditional.lean`) : **piste A terminée**, sans `sorry`, axiomes standard uniquement. Hypothèse affaiblie de « k = 50 » à « il existe k » (signalé dans #4).
- Prochaine étape : faire relire l'hypothèse ; préparer le dossier Fable de la piste B (preuve élémentaire).
- Lecture de Maynard (2016) : le théorème 3.1 traite des formes linéaires a_i·n + b_i distinctes, à pentes différentes, ce qui couvre `HypMaynard` (déduction rédigée, étape Bombieri-Vinogradov à faire valider). Dans Polymath8b (arXiv v4), DHL[50,2] porte sur des translatés n + h_i ; la remarque citée par Kim pour les pentes différentes n'a pas été trouvée.
- Note d'une page (`docs/note/`) envoyée à Samuel Zamour (LMO) pour faire relire la déduction de `HypMaynard`. En attente de réponse.
- Piste B préparée. Remarque utile : avec u = d = K = 1, l'identité de Kim donne n = 6r + 1, n + 1 = 2(3r + 1), n + 2 = 3(2r + 1) ; comme A < 2B, exiger P(A) > B force A premier, donc le théorème de Dirichlet seul ne suffit pas dans cette construction exacte.
- Exploration : motif '>>' pour 16,4 % des n ≤ 2·10^6 ; 1,6 % dans la famille (m² − 1, m², m² + 1) ; dans les familles (p^K − 2, p^K − 1, p^K), motif pour la plupart des K ≤ 45. Pour p = 2, cela revient à P(2^(K−1) − 1) > P(2^K − 1), hors de portée des minorations connues de P(2^m − 1).
- Dossier et script de lot prêts (`fable/`), testés hors ligne. Tour 1 à lancer par Tristan.
- Tour 1 lancé par Tristan (lot `msgbatch_01C3vaTtgmPbsiJrzkG4UKHh`, 5 angles, Fable 5.2, effort `high`, `max_tokens` 64 000). Résultat : les 5 requêtes ont fini sur `max_tokens`, avec les 64 000 jetons en réflexion et aucune réponse écrite. Le script ne gardait que le texte de la réponse : les fichiers de résultat ne contenaient que l'en-tête, et la console parlait seulement de réponse « coupée ».
- Diagnostic : sur Fable 5.2, le texte de la réflexion n'est renvoyé que si la requête demande `thinking.display = "summarized"` ; par défaut, les blocs arrivent vides (documentation de l'API consultée le 7 déc. 2026). Le tour 1 ne l'a pas demandé : sa réflexion n'est pas récupérable, et relancer `recuperer` ne donnera que les jetons et les coûts.
- `lot.py` corrigé (#8) : les requêtes demandent le résumé de réflexion ; chaque fichier contient la réponse puis ce résumé, marqué non vérifié ; les requêtes sans réponse écrite sont signalées ; `recuperer` est relançable sans doublon dans `journal.csv` ; message explicite après un lot de test. 8 tests hors ligne réussis, aucune requête Fable envoyée.
- Prochaine idée : avant de relancer un tour, décider comment laisser de la place à la réponse (plus de `max_tokens`, effort plus bas, ou consigne demandant d'écrire la réponse avant d'épuiser le budget). À décider par Tristan.
