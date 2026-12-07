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

-- Lemme 8 de Kim (deux premiers donnent un triplet décroissant)
#print axioms Erdos372Projet.lemme8

-- Piste A : l'hypothèse de Maynard implique erdos_372 (l'hypothèse est un argument, pas un axiome)
#print axioms Erdos372Projet.erdos_372_of_maynard

-- Même théorème, énoncé avec le type exact de `Erdos372.erdos_372` (formal-conjectures)
#print axioms Erdos372Projet.erdos_372_of_maynard_enonce_officiel
