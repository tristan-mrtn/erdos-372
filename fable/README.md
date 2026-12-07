# Piste B : requêtes Fable

Ce dossier prépare les tentatives de preuve élémentaire confiées à Claude Fable 5.2. **Claude ne lance jamais ces requêtes : c'est Tristan qui les lance, avec sa clé API.**

## Contenu
- `dossier.md` : le dossier commun envoyé à chaque requête (énoncé, état de l'art, identité de Kim généralisée, données numériques, obstacles connus, format de réponse attendu). En anglais.
- `tours/tour1.json` : le tour 1, cinq angles indépendants, effort `high`, `max_tokens` = 128 000, le maximum de sortie de Fable 5.2 (64 000 au premier lancement, entièrement consommés par la réflexion).
- `tours/tour2.json` et `dossier-tour2.md` : le tour 2, deux requêtes (critique à froid de la preuve du tour 1, plan de formalisation Lean de `HypDensite`), effort `high`, 128 000 jetons ; coût maximal environ 5,20 $. Un tour peut nommer son propre dossier avec le champ `"dossier"` (fichier de `fable/`) ; sans ce champ, c'est `dossier.md`.
- `lot.py` : envoi en lot (Message Batches, moitié prix) avec plafond de dépense, suivi, récupération et journal des coûts.
- `test_lot.py` : tests hors ligne du script (aucun appel réseau).
- `donnees/` : sorties des scripts d'exploration citées dans le dossier.
- Créés à l'usage : `lots/` (métadonnées de chaque lot), `resultats/<lot>/` (un fichier par angle : la réponse, puis le résumé de réflexion renvoyé par l'API), `journal.csv` (jetons et coût réel de chaque requête).

## Procédure
```sh
pip install anthropic
export ANTHROPIC_API_KEY=...            # jamais dans un fichier du dépôt

# 0. Coût maximal, sans rien envoyer
python3 fable/lot.py estimer --tour fable/tours/tour1.json

# 1. Test du circuit avec Sonnet 5.5 (effort low, 2000 jetons) : quelques centimes
python3 fable/lot.py lancer --tour fable/tours/tour1.json --test
python3 fable/lot.py statut --lot <identifiant>
python3 fable/lot.py recuperer --lot <identifiant>   # relançable sans doublon

# 2. Le vrai tour 1 avec Fable 5.2 (coût maximal affiché avant confirmation, environ 12,90 $)
python3 fable/lot.py lancer --tour fable/tours/tour1.json --budget 14

# 3. Le tour 2 (coût maximal environ 5,20 $, sous le plafond par défaut de 10 $)
python3 fable/lot.py estimer --tour fable/tours/tour2.json
python3 fable/lot.py lancer --tour fable/tours/tour2.json
```

À 128 000 jetons, le coût maximal du tour 1 dépasse le plafond par défaut (10 $) : sans `--budget 14`, le script refuse de lancer. 128 000 est le maximum de sortie de Fable 5.2, y compris en lot : si la réflexion consomme encore tout, il faudra jouer sur l'effort ou la consigne, pas sur les jetons.

Le script refuse de lancer si le coût maximal dépasse `--budget` (10 $ par défaut) et demande de taper « oui ». Le coût maximal suppose que chaque réponse atteint `max_tokens` : le coût réel, noté dans `journal.csv`, est en général plus bas.

Le lot de test (Sonnet 5.5, 2000 jetons) vérifie seulement le circuit : une réponse absente ou coupée y est normale et ne dit rien de ce que donnera Fable. `recuperer` le rappelle à la fin.

## Lire les résultats
- Chaque fichier `resultats/<lot>/<angle>.md` contient un en-tête (modèle, effort, jetons, coût, raison de fin), la réponse, puis la réflexion renvoyée par l'API.
- Cette réflexion est un **résumé produit par l'API, pas la réflexion complète, et rien n'y est vérifié** : ne rien en citer sans l'avoir testé (`scripts/`). Les requêtes la demandent explicitement (`thinking.display = "summarized"`) ; sans ce réglage, Fable 5.2 renvoie des blocs de réflexion vides et la réflexion n'est pas récupérable après coup. C'est le cas du tour 1, lancé avant ce réglage.
- Une requête **sans réponse écrite** (`max_tokens` atteint pendant la réflexion, ou requête en erreur) est marquée « AUCUNE RÉPONSE ÉCRITE » en tête de son fichier et signalée dans la console.
- `recuperer` peut être relancé : les fichiers sont réécrits et les lignes du lot dans `journal.csv` sont remplacées, sans doublon (un doublon laissé par une version antérieure du script est aussi retiré).

## Après un tour
1. Committer `lots/`, `resultats/` et `journal.csv` sur une branche, ouvrir une PR (traçabilité).
2. Lire les réponses ; tester numériquement chaque affirmation (`scripts/`) avant d'y croire.
3. Pour la piste la plus prometteuse : tour 2 (effort `xhigh`, `max_tokens` 128 000, le maximum) dans un contexte neuf, puis une requête de critique à froid.
4. Ajouter une ligne au registre de `docs/usage-ia.md` par tour.
