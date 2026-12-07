# Erdős #372 : P(n) > P(n+1) > P(n+2) une infinité de fois

P(n) désigne le plus grand facteur premier de n. Erdős et Pomerance (1978) ont demandé s'il existe une infinité de n avec P(n) > P(n+1) > P(n+2), en ajoutant qu'ils passaient peut-être à côté d'une preuve simple. Balog (2001) a répondu oui, avec des méthodes de crible.

Énoncé Lean (formal-conjectures, `FormalConjectures/ErdosProblems/372.lean`, marqué `research solved` mais encore en `sorry`) :

```lean
theorem erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite
```

## Objectifs

| Piste | But | Statut |
|---|---|---|
| A | Preuve Lean **conditionnelle** : « deux premiers parmi k formes linéaires a_i·r + 1 (Maynard) » ⇒ `erdos_372`, en suivant la preuve de Kim (2020) | **fait** (#4), sans `sorry` ; l'hypothèse reste à faire relire |
| B | Chercher une preuve **élémentaire** (sans crible), la question d'Erdős et Pomerance | preuve trouvée dans la famille x² − 2 (Fable, tour 1), formalisée en Lean (#12 à #23) ; relecture humaine à faire |
| C | Si B aboutit : preuve Lean **inconditionnelle** et PR vers formal-conjectures pour retirer le `sorry` | preuve Lean sans hypothèse : `Erdos372Projet.erdos_372` (`lean/Erdos372/Densite.lean`, #23) ; PR vers formal-conjectures à préparer |

Voir `docs/plan.md` pour le détail des étapes et `docs/etat-de-l-art.md` pour la bibliographie.

## Organisation

- `main` reste toujours propre : tout passe par une branche et une pull request.
- Une issue par tâche, liée à sa PR.
- Toute preuve Lean est vérifiée par `lake build` et `#print axioms` (seulement `propext`, `Classical.choice`, `Quot.sound`, plus les hypothèses nommées pour la piste A).
- Les commits sont au nom de Tristan Martin uniquement ; le rôle de l'IA est crédité dans les preuves et la documentation (voir ci-dessous).

## Usage de l'IA

Ce projet est mené avec l'aide de modèles Claude (Anthropic). En résumé :

- **Claude Opus 5.5** (`claude-opus-5-5`) dans claude.ai, pour le pilotage, la bibliographie, les scripts et le Lean. L'effort y est réglé automatiquement par l'application, donc tout ce qui en sort est revérifié par Lean ou par un script.
- **Claude Fable 5.2** (`claude-fable-5-2`) via l'API (Message Batches), pour les tentatives de preuve de la piste B, avec un effort fixé dans chaque requête : `high` pour explorer, `xhigh` pour développer et critiquer.
- **Claude Code** (facultatif), avec modèle et effort fixés au lancement (`--model`, `--effort`).

Le détail, les règles et le registre de chaque contribution sont dans [`docs/usage-ia.md`](docs/usage-ia.md). Chaque fichier de preuve et chaque PR indiquent le modèle, l'effort et le rôle de l'IA.

## Arborescence

```
docs/      état de l'art, plan, notes de recherche
lean/      projet Lean (dépend de formal-conjectures, commit épinglé)
scripts/   vérifications numériques
fable/     dossiers et scripts pour les requêtes Fable (batch)
```

## Vérifier

```sh
python3 scripts/verifie_kim.py     # nécessite sympy
cd lean && lake exe cache get && lake build
bash ../scripts/verif_axiomes.sh   # depuis lean/ : axiomes des théorèmes terminés
```

La CI GitHub (`.github/workflows/verification.yml`) refait ces trois vérifications sur chaque PR. Les théorèmes déclarés terminés sont listés dans `lean/Verif.lean` : la CI échoue si l'un d'eux utilise `sorry` ou un axiome autre que `propext`, `Classical.choice` et `Quot.sound`.
