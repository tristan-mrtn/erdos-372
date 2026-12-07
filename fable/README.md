# Piste B : requêtes Fable

Ce dossier prépare les tentatives de preuve élémentaire confiées à Claude Fable 5.2. **Claude ne lance jamais ces requêtes : c'est Tristan qui les lance, avec sa clé API.**

## Contenu
- `dossier.md` : le dossier commun envoyé à chaque requête (énoncé, état de l'art, identité de Kim généralisée, données numériques, obstacles connus, format de réponse attendu). En anglais.
- `tours/tour1.json` : le tour 1, cinq angles indépendants, effort `high`, `max_tokens` = 64 000.
- `lot.py` : envoi en lot (Message Batches, moitié prix) avec plafond de dépense, suivi, récupération et journal des coûts.
- `test_lot.py` : tests hors ligne du script (aucun appel réseau).
- `donnees/` : sorties des scripts d'exploration citées dans le dossier.
- Créés à l'usage : `lots/` (métadonnées de chaque lot), `resultats/<lot>/` (une réponse par angle), `journal.csv` (jetons et coût réel de chaque requête).

## Procédure
```sh
pip install anthropic
export ANTHROPIC_API_KEY=...            # jamais dans un fichier du dépôt

# 0. Coût maximal, sans rien envoyer
python3 fable/lot.py estimer --tour fable/tours/tour1.json

# 1. Test du circuit avec Sonnet 5.5 (effort low, 2000 jetons) : quelques centimes
python3 fable/lot.py lancer --tour fable/tours/tour1.json --test
python3 fable/lot.py statut --lot <identifiant>
python3 fable/lot.py recuperer --lot <identifiant>

# 2. Le vrai tour 1 avec Fable 5.2 (coût maximal affiché avant confirmation, environ 6,50 $)
python3 fable/lot.py lancer --tour fable/tours/tour1.json --budget 8
```

Le script refuse de lancer si le coût maximal dépasse `--budget` (10 $ par défaut) et demande de taper « oui ». Le coût maximal suppose que chaque réponse atteint `max_tokens` : le coût réel, noté dans `journal.csv`, est en général plus bas.

## Après un tour
1. Committer `lots/`, `resultats/` et `journal.csv` sur une branche, ouvrir une PR (traçabilité).
2. Lire les réponses ; tester numériquement chaque affirmation (`scripts/`) avant d'y croire.
3. Pour la piste la plus prometteuse : tour 2 (effort `xhigh`, `max_tokens` 128 000) dans un contexte neuf, puis une requête de critique à froid.
4. Ajouter une ligne au registre de `docs/usage-ia.md` par tour.
