import Erdos372

/-!
# Finished theorems

Every theorem listed here must be proved without `sorry` and use only the axioms `propext`,
`Classical.choice` and `Quot.sound`. Otherwise the script `scripts/check_axioms.sh` (run by the
CI) fails.
-/

-- Track B, step 1: peaks of P are never adjacent, triplet lemma (family x² − 2)
#print axioms Erdos372Project.not_isPeak_and_isPeak_succ
#print axioms Erdos372Project.triplet
#print axioms Erdos372Project.exists_not_isPeak

-- Track B: DensityHypothesis implies erdos_372 (the hypothesis is an argument, not an axiom)
#print axioms Erdos372Project.erdos_372_of_densityHypothesis
#print axioms Erdos372Project.erdos_372_of_densityHypothesis_official

-- Track B, step 2a: Mertens' first theorem (upper and lower bounds)
#print axioms Erdos372Project.mertens_upper
#print axioms Erdos372Project.mertens_lower_pred

-- Track B, step 2b: the character χ₈, summation by parts, L(N) ≥ 1/3
#print axioms Erdos372Project.chi_mul
#print axioms Erdos372Project.abs_sum_Ioc_chi_le
#print axioms Erdos372Project.abel_ineq
#print axioms Erdos372Project.abs_Lchi_sub_le
#print axioms Erdos372Project.Lchi_ge
#print axioms Erdos372Project.abs_sum_chi_log_le

-- Track B, step 2c: Mertens for the primes ≡ ±1 (mod 8), upper bound (lemmas 4 to 6)
#print axioms Erdos372Project.sum_chi_log_eq
#print axioms Erdos372Project.abs_sum_fChi_le
#print axioms Erdos372Project.sum_vonMangoldt_div_le
#print axioms Erdos372Project.sum_one_add_chi_vonMangoldt_le
#print axioms Erdos372Project.sum_primesLE_one_add_chi_le

-- Track B, step 3a: roots of x² ≡ 2 modulo p^j (lemma 1 of the critique, local bound)
#print axioms Erdos372Project.not_four_dvd_sq_sub_two
#print axioms Erdos372Project.mod_eight_of_dvd
#print axioms Erdos372Project.modEq_or_dvd_add
#print axioms Erdos372Project.card_rootsUpTo_le
#print axioms Erdos372Project.card_rootsUpTo_le_two
#print axioms Erdos372Project.vonMangoldt_mul_card_rootsUpTo_le
#print axioms Erdos372Project.card_nonRoots_le

-- Track B, step 3b: finite sieve by the Chinese remainder theorem (lemma 10 of the critique)
#print axioms Erdos372Project.card_goodResidues_le
#print axioms Erdos372Project.card_sieve_le
#print axioms Erdos372Project.card_sieve_le_real
#print axioms Erdos372Project.prod_one_sub_le_exp
#print axioms Erdos372Project.card_sieve_le_exp

-- Track B, step 3c: Chebyshev step on ∏ (x² − 2) (lemmas 2, 8 and 9 of the critique)
#print axioms Erdos372Project.sm_le_log
#print axioms Erdos372Project.sm_eq_log
#print axioms Erdos372Project.log_le_sm
#print axioms Erdos372Project.sum_sm_eq
#print axioms Erdos372Project.sum_sm_le
#print axioms Erdos372Project.sum_log_ge
#print axioms Erdos372Project.star_inequality

-- Track B, step 3d: blocks of primes q ≡ ±1 (mod 8) (instead of lemma 11 of the critique)
#print axioms Erdos372Project.sum_vonMangoldt_div_ge
#print axioms Erdos372Project.sum_block_ge
#print axioms Erdos372Project.sum_block_le
#print axioms Erdos372Project.block_ge
#print axioms Erdos372Project.exists_primeSet

-- Track B, step 3e: DensityHypothesis, then erdos_372 without hypothesis
#print axioms Erdos372Project.densityHypothesis_holds
#print axioms Erdos372Project.erdos_372

-- Same theorem, stated with the exact type of `Erdos372.erdos_372` (formal-conjectures)
#print axioms Erdos372Project.erdos_372_official
