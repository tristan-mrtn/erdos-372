# Consignes pour Claude (Claude Code ou autre)

- Lire `docs/plan.md` et `docs/etat-de-l-art.md` avant de commencer.
- Travailler sur une branche, jamais directement sur `main` ; une PR par tâche.
- Tenir `docs/journal.md` à jour après chaque tentative (ce qui a été essayé, résultat, prochaine idée), avant de passer à la suite.
- Lean : ne jamais modifier l'énoncé de `erdos_372` ni l'hypothèse de la piste A sans le signaler explicitement. Pas de `sorry`, pas d'axiome ajouté dans une PR marquée « terminée ». Vérifier avec `#print axioms`.
- Toute affirmation mathématique non triviale est testée numériquement (`scripts/`) avant d'être formalisée.
- Ne jamais lancer de requête Fable payante : préparer le dossier, Tristan lance le script.
- Commits : auteur Tristan Martin <tristan.mrtn.pro@gmail.com>, sans ligne Co-Authored-By. Le rôle de Claude se crédite dans l'en-tête des fichiers de preuve, le README et la description des PR.
- Après chaque contribution, ajouter une ligne au registre de `docs/usage-ia.md` (date, PR, outil, modèle exact, effort, rôle, vérification) et reprendre ces informations dans la description de la PR.

## Reprise : état du projet au 7 décembre 2026 (après la PR #18)

À lire en premier dans une conversation neuve, avec la fin de `docs/journal.md` et `docs/plan.md`.

- **But** : une preuve Lean complète et sans condition de `Erdos372.erdos_372` (formal-conjectures), par la preuve élémentaire trouvée par Fable au tour 1 dans la famille n = x² − 2 (n + 1 = (x − 1)(x + 1), n + 2 = x²). Elle fermerait le `sorry` de formal-conjectures (piste C) et rendrait éligible la fiche JSP-000307 du prix Justin Sun (« Lean proof : No » ; priorité au premier commit d'une preuve complète).
- **Fait en Lean** (`lean/Erdos372/`, CI verte au premier essai pour #12, #14 et #17) :
  - `PisteB.lean` (#12) : pics jamais voisins, lemme du triplet, `HypDensite ⇒ erdos_372`, y compris avec l'énoncé officiel ;
  - `Mertens.lean` (#14) : Σ_{p ≤ n} log p / p ≤ log n + log 4, la minoration, `sub_one_le_nat_div` ;
  - `Caractere.lean` (#17) : `chi` (χ₈ réel, complètement multiplicatif), `abel_ineq`, `Lchi N = Σ_{m ≤ N} χ₈(m)/m ≥ 1/3`, `|Lchi N − Lchi M| ≤ 2/(M + 1)`, `|Σ χ₈(n) log n / n| ≤ 2` ;
  - `MertensMod8.lean` (#18, **résultat de la CI à vérifier**) : `sum_chi_log_eq`, `abs_sum_fChi_le` (|Σ χ₈(d)Λ(d)/d| ≤ 3(2 + 2(log 4 + 4)) ≈ 38,3), `sum_vonMangoldt_div_le`, `sum_one_add_chi_vonMangoldt_le` (lemme 6) et `sum_primesLE_one_add_chi_le`.
- **Reste** : l'étape 3, `HypDensite` (voir `docs/plan.md`), en suivant les lemmes 1 à 3 et 7 à 11 de la critique du tour 2 (`fable/resultats/msgbatch_01LyWkzVyEsgo9hcqHDtyc4r/t2-critique.md`, section 4) : comptages modulo p^j des racines de x² ≡ 2, crible fini (lemme chinois), étape de Tchebychev sur ∏(x² − 2), dichotomie selon que Σ_{q ≡ ±1 (8)} 1/q converge ou non, assemblage ; puis `erdos_372` sans hypothèse, contrôlé par `#print axioms` dans `lean/Verif.lean`. Le plan Lean de Fable (`t2-plan-lean.md`, même dossier) contient des fragments non compilés réutilisables.
- **Méthode qui a marché** :
  - Lean ne s'installe pas dans la session Claude (le réseau bloque l'installateur et le cache de Mathlib). On compile par la CI de la PR, en 2 minutes environ ; en cas d'échec, la CI recopie les erreurs Lean dans un commentaire de la PR, à lire avec l'outil GitHub (`pull_request_read`, méthodes `get_check_runs` et `get_comments`).
  - Avant d'écrire, vérifier le nom et l'énoncé exacts de chaque lemme de Mathlib dans ses sources, au commit épinglé dans `lean/lake-manifest.json` (Mathlib `0df444a`, v4.33.1 ; formal-conjectures `599cfdf`) : un clone partiel du dépôt public suffit. Mathlib n'a pas de théorème de Mertens ; il a θ, ψ et leurs bornes (`Chebyshev`), `ZMod.χ₈`, la fonction `Λ` et l'échange de sommes `ArithmeticFunction.sum_Ioc_mul_eq_sum_sum`.
  - Écriture défensive : `first | … | …` quand un nom est incertain, `calc` avec des termes plutôt que de longues chaînes de `rw`, `linarith` ou `nlinarith` pour les étapes linéaires, `ring` pour les identités (divisions comprises). Le corps de `∑ x ∈ s, …` s'arrête avant `+` et `−` : parenthéser.
  - L'outil GitHub ne peut ni créer ni modifier de PR (erreur 403) : pousser la branche et donner à Tristan un lien `compare` prérempli (titre, description avec l'usage de l'IA). Tristan ouvre et fusionne les PR lui-même.
  - Les lots Fable (`fable/lot.py`) sont lancés par Tristan, jamais par Claude ; la clé d'API reste dans une variable d'environnement.
- **Points ouverts hors Lean** : nouveauté par rapport à Balog (2001, Studia Sci. Math. Hungar. 38, 45-50, DOI 10.1556/sscmath.38.2001.1-4.3), à lire si Tristan obtient l'article (ne pas le committer) ; relecture humaine de la preuve avant toute annonce.
