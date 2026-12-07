# Consignes pour Claude (Claude Code ou autre)

- Lire `docs/plan.md` et `docs/etat-de-l-art.md` avant de commencer.
- Travailler sur une branche, jamais directement sur `main` ; une PR par tâche.
- Tenir `docs/journal.md` à jour après chaque tentative (ce qui a été essayé, résultat, prochaine idée), avant de passer à la suite.
- Lean : ne jamais modifier l'énoncé de `erdos_372` ni l'hypothèse de la piste A sans le signaler explicitement. Pas de `sorry`, pas d'axiome ajouté dans une PR marquée « terminée ». Vérifier avec `#print axioms`.
- Toute affirmation mathématique non triviale est testée numériquement (`scripts/`) avant d'être formalisée.
- Ne jamais lancer de requête Fable payante : préparer le dossier, Tristan lance le script.
- Commits : auteur Tristan Martin <tristan.mrtn.pro@gmail.com>, sans ligne Co-Authored-By. Le rôle de Claude se crédite dans l'en-tête des fichiers de preuve, le README et la description des PR.
- Après chaque contribution, ajouter une ligne au registre de `docs/usage-ia.md` (date, PR, outil, modèle exact, effort, rôle, vérification) et reprendre ces informations dans la description de la PR.
