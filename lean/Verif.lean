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

-- Piste B, étape 1 : pics de P jamais voisins, lemme du triplet (famille x² − 2)
#print axioms Erdos372Projet.pas_deux_pics_consecutifs
#print axioms Erdos372Projet.triplet
#print axioms Erdos372Projet.existe_non_pic

-- Piste B : HypDensite implique erdos_372 (l'hypothèse est un argument, pas un axiome)
#print axioms Erdos372Projet.erdos_372_of_densite
#print axioms Erdos372Projet.erdos_372_of_densite_enonce_officiel

-- Piste B, étape 2a : premier théorème de Mertens (majoration et minoration)
#print axioms Erdos372Projet.mertens_maj
#print axioms Erdos372Projet.mertens_min_pred

-- Piste B, étape 2b : caractère χ₈, sommation par parties, L(N) ≥ 1/3
#print axioms Erdos372Projet.chi_mul
#print axioms Erdos372Projet.abs_sum_Ioc_chi_le
#print axioms Erdos372Projet.abel_ineq
#print axioms Erdos372Projet.abs_Lchi_sub_le
#print axioms Erdos372Projet.Lchi_ge
#print axioms Erdos372Projet.abs_sum_chi_log_le

-- Piste B, étape 2c : Mertens pour les premiers ≡ ±1 (mod 8), majoration (lemmes 4 à 6)
#print axioms Erdos372Projet.sum_chi_log_eq
#print axioms Erdos372Projet.abs_sum_fChi_le
#print axioms Erdos372Projet.sum_vonMangoldt_div_le
#print axioms Erdos372Projet.sum_one_add_chi_vonMangoldt_le
#print axioms Erdos372Projet.sum_primesLE_one_add_chi_le

-- Piste B, étape 3a : racines de x² ≡ 2 modulo p^j (lemme 1 de la critique, majoration locale)
#print axioms Erdos372Projet.not_four_dvd_sq_sub_two
#print axioms Erdos372Projet.mod_eight_of_dvd
#print axioms Erdos372Projet.modEq_or_dvd_add
#print axioms Erdos372Projet.card_racines_le
#print axioms Erdos372Projet.card_racines_le_two
#print axioms Erdos372Projet.vonMangoldt_mul_card_racines_le
#print axioms Erdos372Projet.card_non_racines_le

-- Piste B, étape 3b : crible fini par le lemme chinois (lemme 10 de la critique)
#print axioms Erdos372Projet.card_bonsResidus_le
#print axioms Erdos372Projet.card_crible_le
#print axioms Erdos372Projet.card_crible_le_reel
#print axioms Erdos372Projet.prod_one_sub_le_exp
#print axioms Erdos372Projet.card_crible_le_exp

-- Piste B, étape 3c : étape de Tchebychev sur ∏ (x² − 2) (lemmes 2, 8 et 9 de la critique)
#print axioms Erdos372Projet.sm_le_log
#print axioms Erdos372Projet.sm_eq_log
#print axioms Erdos372Projet.log_le_sm
#print axioms Erdos372Projet.sum_sm_eq
#print axioms Erdos372Projet.sum_sm_le
#print axioms Erdos372Projet.sum_log_ge
#print axioms Erdos372Projet.etoile

-- Piste B, étape 3d : blocs de premiers q ≡ ±1 (mod 8) (à la place du lemme 11 de la critique)
#print axioms Erdos372Projet.sum_vonMangoldt_div_ge
#print axioms Erdos372Projet.sum_bloc_ge
#print axioms Erdos372Projet.sum_bloc_le
#print axioms Erdos372Projet.bloc_ge
#print axioms Erdos372Projet.exists_ensemble

-- Piste B, étape 3e : HypDensite, puis erdos_372 sans hypothèse
#print axioms Erdos372Projet.hypDensite
#print axioms Erdos372Projet.erdos_372

-- Même théorème, énoncé avec le type exact de `Erdos372.erdos_372` (formal-conjectures)
#print axioms Erdos372Projet.erdos_372_enonce_officiel
