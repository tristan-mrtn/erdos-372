import Mathlib

/-!
# Piste B, étape 2a : premier théorème de Mertens (forme élémentaire)

Absent de Mathlib v4.33.1. On démontre les deux inégalités utiles pour la suite :

* `mertens_maj` : `∑_{p ≤ n} log p / p ≤ log n + log 4` pour tout `n` ;
* `mertens_min_pred` : `log n − 1 ≤ ∑_{p ≤ n} log p / (p − 1)` pour `n ≥ 1`.

Preuve classique à partir de `log n! = ∑_{p ≤ n} v_p(n!) log p` :
* `v_p(n!) ≥ ⌊n/p⌋ ≥ n/p − 1` (formule de Legendre), `log n! ≤ n log n` et la borne de
  Tchebychev `θ(n) ≤ n log 4` (Mathlib) donnent la majoration ;
* `v_p(n!) ≤ n/(p − 1)` (Mathlib) et la minoration de Stirling `log n! ≥ n log n − n` (Mathlib)
  donnent la minoration.

Usage de l'IA : énoncés et preuves rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application) ; vérifiés par `lake build` et `#print axioms` dans la CI.
Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Finset

/-- `log n! = ∑_{p ≤ n} v_p(n!) log p`. -/
lemma log_factorial_eq_sum (n : ℕ) :
    Real.log (Nat.factorial n : ℝ) =
      ∑ p ∈ Nat.primesLE n, ((Nat.factorial n).factorization p : ℝ) * Real.log p := by
  rw [Real.log_nat_eq_sum_factorization, Finsupp.sum, Nat.support_factorization]
  refine Finset.sum_congr ?_ (fun _ _ => rfl)
  ext p
  rw [Nat.mem_primeFactors, Nat.mem_primesLE]
  constructor
  · rintro ⟨hp, hdvd, _⟩
    exact ⟨(hp.dvd_factorial).mp hdvd, hp⟩
  · rintro ⟨hpn, hp⟩
    exact ⟨hp, (hp.dvd_factorial).mpr hpn, Nat.factorial_ne_zero n⟩

/-- Premier terme de la formule de Legendre : `⌊n / p⌋ ≤ v_p(n!)`. -/
lemma div_le_factorization_factorial {p : ℕ} (hp : p.Prime) (n : ℕ) :
    n / p ≤ (Nat.factorial n).factorization p := by
  rcases Nat.lt_or_ge n p with h | h
  · rw [Nat.div_eq_of_lt h]
    exact Nat.zero_le _
  · rw [Nat.factorization_factorial hp (Nat.lt_add_one (Nat.log p n))]
    have hlog : 0 < Nat.log p n := Nat.log_pos hp.one_lt h
    have h1 : 1 ∈ Finset.Ico 1 (Nat.log p n + 1) := by
      rw [Finset.mem_Ico]
      omega
    have h2 := Finset.single_le_sum (f := fun i => n / p ^ i) (fun i _ => Nat.zero_le _) h1
    simpa using h2

/-- `n / p − 1 ≤ ⌊n / p⌋` dans `ℝ`. -/
lemma sub_one_le_nat_div (n p : ℕ) (hp : 0 < p) : (n : ℝ) / p - 1 ≤ ((n / p : ℕ) : ℝ) := by
  have hp' : (0 : ℝ) < p := by exact_mod_cast hp
  have h1 : (p : ℝ) * ((n / p : ℕ) : ℝ) + ((n % p : ℕ) : ℝ) = n := by
    exact_mod_cast Nat.div_add_mod n p
  have h2 : ((n % p : ℕ) : ℝ) < p := by exact_mod_cast Nat.mod_lt n hp
  rw [sub_le_iff_le_add]
  first
  | rw [div_le_iff₀ hp']
  | rw [div_le_iff hp']
  nlinarith

/-- **Premier théorème de Mertens, majoration** : `∑_{p ≤ n} log p / p ≤ log n + log 4`. -/
theorem mertens_maj (n : ℕ) :
    ∑ p ∈ Nat.primesLE n, Real.log p / p ≤ Real.log n + Real.log 4 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have h0 : Nat.primesLE 0 = ∅ := by
      first
      | decide
      | rfl
      | simp [Nat.primesLE, Nat.primesBelow]
    have h4 : (0 : ℝ) ≤ Real.log 4 := Real.log_nonneg (by norm_num)
    rw [h0, Finset.sum_empty]
    simpa using h4
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  -- `log n! ≥ n ∑ log p / p − θ(n)`
  have hlow : (n : ℝ) * ∑ p ∈ Nat.primesLE n, Real.log p / p - Chebyshev.theta n ≤
      Real.log (Nat.factorial n : ℝ) := by
    rw [log_factorial_eq_sum, Chebyshev.theta_eq_sum_primesLE_log, Finset.mul_sum,
      ← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro p hpmem
    have hp : p.Prime := (Nat.mem_primesLE.mp hpmem).2
    have hlog : 0 ≤ Real.log p := Real.log_nonneg (by exact_mod_cast hp.one_lt.le)
    have h1 : (n : ℝ) / p - 1 ≤ ((n / p : ℕ) : ℝ) := sub_one_le_nat_div n p hp.pos
    have h2 : ((n / p : ℕ) : ℝ) ≤ ((Nat.factorial n).factorization p : ℝ) := by
      exact_mod_cast div_le_factorization_factorial hp n
    calc (n : ℝ) * (Real.log p / p) - Real.log p = ((n : ℝ) / p - 1) * Real.log p := by ring
      _ ≤ ((Nat.factorial n).factorization p : ℝ) * Real.log p :=
          mul_le_mul_of_nonneg_right (h1.trans h2) hlog
  -- `log n! ≤ n log n`
  have hup : Real.log (Nat.factorial n : ℝ) ≤ n * Real.log n := by
    have h' : ((Nat.factorial n : ℕ) : ℝ) ≤ (n : ℝ) ^ n := by
      exact_mod_cast Nat.factorial_le_pow n
    calc Real.log (Nat.factorial n : ℝ) ≤ Real.log ((n : ℝ) ^ n) :=
          Real.log_le_log (by exact_mod_cast Nat.factorial_pos n) h'
      _ = n * Real.log n := by rw [Real.log_pow]
  -- `θ(n) ≤ n log 4`
  have hθ : Chebyshev.theta n ≤ Real.log 4 * n := Chebyshev.theta_le_log4_mul_x (by positivity)
  have hsum : (n : ℝ) * ∑ p ∈ Nat.primesLE n, Real.log p / p ≤
      (n : ℝ) * (Real.log n + Real.log 4) := by
    linarith
  exact le_of_mul_le_mul_left hsum hn'

/-- **Premier théorème de Mertens, minoration** : pour `n ≥ 1`,
`log n − 1 ≤ ∑_{p ≤ n} log p / (p − 1)`. -/
theorem mertens_min_pred {n : ℕ} (hn : 1 ≤ n) :
    Real.log n - 1 ≤ ∑ p ∈ Nat.primesLE n, Real.log p / (p - 1) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  -- `log n! ≤ n ∑ log p / (p − 1)`, car `v_p(n!) ≤ n / (p − 1)`
  have hup : Real.log (Nat.factorial n : ℝ) ≤
      n * ∑ p ∈ Nat.primesLE n, Real.log p / (p - 1) := by
    rw [log_factorial_eq_sum, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro p hpmem
    have hp : p.Prime := (Nat.mem_primesLE.mp hpmem).2
    have hp1 : (1 : ℝ) < p := by exact_mod_cast hp.one_lt
    have hlog : 0 ≤ Real.log p := Real.log_nonneg hp1.le
    have hv : ((Nat.factorial n).factorization p : ℝ) ≤ (n : ℝ) / (p - 1) := by
      have h : (Nat.factorial n).factorization p ≤ n / (p - 1) :=
        Nat.factorization_factorial_le_div_pred hp n
      have h' : ((n / (p - 1) : ℕ) : ℝ) ≤ (n : ℝ) / ((p - 1 : ℕ) : ℝ) := Nat.cast_div_le
      have hcast : ((p - 1 : ℕ) : ℝ) = (p : ℝ) - 1 := by
        rw [Nat.cast_sub hp.one_lt.le, Nat.cast_one]
      rw [hcast] at h'
      exact le_trans (by exact_mod_cast h) h'
    calc ((Nat.factorial n).factorization p : ℝ) * Real.log p ≤
          ((n : ℝ) / (p - 1)) * Real.log p := mul_le_mul_of_nonneg_right hv hlog
      _ = n * (Real.log p / (p - 1)) := by ring
  -- `log n! ≥ n log n − n` (Stirling)
  have hst := Stirling.le_log_factorial_stirling (n := n) (by omega)
  have hlogn : 0 ≤ Real.log n := Real.log_nonneg (by exact_mod_cast hn)
  have hpi : 0 ≤ Real.log (2 * Real.pi) := Real.log_nonneg (by linarith [Real.pi_gt_three])
  have hsum : (n : ℝ) * (Real.log n - 1) ≤ n * ∑ p ∈ Nat.primesLE n, Real.log p / (p - 1) := by
    linarith
  exact le_of_mul_le_mul_left hsum hn'

end Erdos372Projet
