import Erdos372

/-!
# Théorèmes déclarés terminés

Chaque théorème listé ici doit être prouvé sans `sorry` et n'utiliser que les axiomes
`propext`, `Classical.choice` et `Quot.sound`. Le script `scripts/verif_axiomes.sh` (lancé par
la CI) échoue sinon. Pour la piste A, l'hypothèse `HypMaynard` est un argument du théorème,
pas un axiome : elle n'apparaît donc pas dans cette liste.
-/

-- Lemme 6 de Kim (construction des suites dont les différences divisent les termes)
#print axioms Erdos372Projet.lemme6
