# Usage de l'IA

Ce projet utilise des modèles Claude (Anthropic). Ce fichier dit précisément lesquels, avec quel réglage d'effort, pour quoi faire, et comment le résultat a été vérifié.

## Principes

1. **Rien n'est accepté sur la parole d'un modèle.** Une preuve compte quand `lake build` passe et que `#print axioms` n'affiche que `propext`, `Classical.choice`, `Quot.sound` (plus, pour la piste A, l'hypothèse `HypMaynard` passée en argument). Une affirmation numérique compte quand le script de `scripts/` qui la vérifie peut être relancé.
2. **Tout est tracé.** Chaque contribution d'une IA a une ligne dans le registre ci-dessous, et la description de la PR correspondante reprend ces informations.
3. **Les commits sont au nom de Tristan Martin.** Le rôle de l'IA est crédité ici, dans l'en-tête des fichiers de preuve et dans les PR, pas dans les commits.
4. **L'énoncé à prouver ne vient jamais de l'IA qui cherche la preuve.** L'énoncé `erdos_372` est celui de formal-conjectures (écrit par des humains), copié sans modification. L'hypothèse `HypMaynard` de la piste A doit être relue par un humain et rattachée à un théorème publié.

## Configurations

| Usage | Outil | Modèle (identifiant API) | Effort | Remarques |
|---|---|---|---|---|
| Pilotage, recherche bibliographique, scripts, Lean | claude.ai, session agent avec espace de travail dans le cloud | Claude Opus 5.5 (`claude-opus-5-5`) | Réglé automatiquement par l'application, variable d'un message à l'autre, non exposé à l'utilisateur | **Non reproductible.** D'où la règle 1 : tout ce qui sort de ces sessions est revérifié par Lean ou par un script. |
| Tentatives de preuve, piste B | API Anthropic, Message Batches (50 % moins cher) | Claude Fable 5.2 (`claude-fable-5-2`) | `high` pour l'exploration ; `xhigh` pour développer une piste et pour la critique ; `max` seulement sur décision explicite (plus lent et plus cher pour un gain souvent faible, selon la documentation d'Anthropic) | Réglages passés dans la requête : `output_config: {"effort": ...}` et `thinking: {"type": "adaptive", "display": "summarized"}` (sans ce dernier, la réflexion n'est pas renvoyée). `max_tokens` = 128 000, le maximum de sortie de Fable 5.2 (64 000 s'est révélé insuffisant au tour 1, consommé entièrement par la réflexion), ce qui plafonne aussi le coût de chaque requête. Chaque requête est journalisée dans `fable/` (identifiant, effort, jetons d'entrée, de sortie et de réflexion, coût réel). |
| Travail Lean en local (facultatif) | Claude Code, version 2.1.321 ou plus | `claude-opus-5-5` ou `claude-fable-5-2`, choisi avec `/model` | Fixé explicitement au lancement : `claude --model claude-opus-5-5 --effort high`. Sans réglage, Claude Code utilise `medium` pour ces modèles. | Indiquer dans la PR le modèle et l'effort de la session. |

## Registre

| Date | PR | Outil | Modèle | Effort | Ce que l'IA a fait | Vérification |
|---|---|---|---|---|---|---|
| 2026-12-07 | commit initial | claude.ai | `claude-opus-5-5` | auto (application) | Tri des problèmes candidats (base teorth/erdosproblems, formal-conjectures, recherches GitHub, OEIS et arXiv), état de l'art, script `verifie_kim.py`, squelette Lean | Script relancé : 5005 paires conformes. Squelette Lean pas encore compilé à cette date. |
| 2026-12-07 | cette PR | claude.ai | `claude-opus-5-5` | auto (application) | Rédaction de ce fichier | Relecture par Tristan |
| 2026-12-07 | #2 | claude.ai | `claude-opus-5-5` | auto (application) | Configuration de la compilation Lean (dépendance épinglée, manifeste), CI GitHub, script de contrôle des axiomes | `lake build` local réussi ; le script échoue bien quand un `sorry` est présent (testé) |
| 2026-12-07 | #3 | claude.ai | `claude-opus-5-5` | auto (application) | Énoncé et preuve Lean du lemme 6 de Kim ; test numérique miroir de la construction Lean | `lake build` réussi, `#print axioms` : `propext`, `Classical.choice`, `Quot.sound` uniquement ; script : construction vérifiée pour k = 1..7 |
| 2026-12-07 | #4 | claude.ai | `claude-opus-5-5` | auto (application) | Énoncé et preuve Lean du lemme 8 et de l'assemblage (piste A) ; reformulation de l'hypothèse (k quelconque) ; test numérique avec les définitions exactes de la preuve | `lake build` sans avertissement ; `#print axioms` : axiomes standard pour les 4 théorèmes de `Verif.lean` ; script : 497 cas conformes ; énoncé identique à celui de formal-conjectures vérifié par `type_of%` |
| 2026-12-07 | #5 | claude.ai | `claude-opus-5-5` | auto (application) | Lecture de Maynard (2016) et de Polymath8b (versions arXiv), rédaction de la déduction de `HypMaynard` | Énoncés recoupés sur la version HTML (ar5iv) de l'article ; **déduction à faire valider par un humain** |
| 2026-12-07 | #6 | claude.ai | `claude-opus-5-5` | auto (application) | Rédaction de la note d'une page pour relecture humaine (LaTeX) | Compilée (1 page A4), relue visuellement ; contenu repris de `docs/etat-de-l-art.md` |
| 2026-12-07 | #7 | claude.ai | `claude-opus-5-5` | auto (application) | Script d'exploration numérique, dossier Fable, angles du tour 1, script de lot avec plafond de dépense et ses tests | Scripts exécutés (résultats dans `fable/donnees/`) ; tests hors ligne de `lot.py` réussis ; aucune requête Fable envoyée |
| 2026-12-07 | #8 | claude.ai | `claude-opus-5-5` | auto (application) | Diagnostic du tour 1 (5 requêtes finies sur `max_tokens`, aucune réponse écrite, réflexion non renvoyée faute de `thinking.display = "summarized"`) ; `lot.py` : résumé de réflexion demandé, réponse puis réflexion dans chaque fichier, requêtes sans réponse signalées, `recuperer` relançable sans doublon, message du lot de test ; 2 tests ajoutés | 8 tests hors ligne de `lot.py` réussis ; réglage `display` vérifié dans la documentation de l'API ; aucune requête Fable envoyée |
| 2026-12-07 | #9 | claude.ai | `claude-opus-5-5` | auto (application) | `max_tokens` du tour 1 porté de 64 000 à 128 000 (à la demande de Tristan) ; tests, plafond de dépense indiqué dans le README et documentation ajustés | 8 tests hors ligne de `lot.py` réussis ; maximum de sortie de Fable 5.2 (128K, sans plafond plus haut en lot) vérifié dans la documentation de l'API ; aucune requête Fable envoyée |
