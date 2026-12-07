import Mathlib
import Erdos372.Caractere

/-!
# Piste B, étape 3a : racines de `x² ≡ 2` modulo `p^j` (lemme 1 de la critique du tour 2)

Faits locaux sur `f(x) = x² − 2`, avec `racines X d = {x ∈ [3, X] : d ∣ x² − 2}`, de cardinal
`N_X(d)` :

* `not_four_dvd_sq_sub_two` : `4 ∤ x² − 2` ; `two_dvd_of_two_dvd_sq_sub_two` : si `x² − 2` est
  pair, `x` l'est ;
* `mod_eight_of_dvd` : un premier impair qui divise `x² − 2` est `≡ ±1 (mod 8)` (`2` est alors un
  carré modulo `p`), donc `χ₈(p) = 1` ;
* `modEq_or_dvd_add` : si `p` est un premier impair et si `p^j` divise `x² − 2` et `y² − 2`,
  alors `x ≡ y (mod p^j)` ou `p^j ∣ x + y` : les racines tiennent en deux classes `±x₀` ;
* `card_racines_pow_le` : `N_X(p^j) ≤ 2 (⌊X/p^j⌋ + 1)` pour `p` premier impair, et
  `card_racines_le` : la même borne pour toute puissance de premier `d` (`N_X(2) ≤ ⌊X/2⌋ + 1`,
  `N_X(2^j) = 0` pour `j ≥ 2`) ; en particulier `N_X(d) ≤ 2` si `d > X` ;
* `vonMangoldt_mul_card_racines_le` (majoration locale, pour l'étape de Tchebychev) :
  `Λ(d) N_X(d) ≤ (1 + χ₈(d)) Λ(d) (X/d + 1)` pour tout `d` ;
* `card_non_racines_le` (pour le crible) : si `q ≡ ±1 (mod 8)` est premier, au plus `q − 2`
  résidus `r ∈ [0, q)` vérifient `r² ≢ 2 (mod q)`.

Vérification numérique préalable : `scripts/verifie_racines.py`.

Usage de l'IA : énoncés et preuves rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application), d'après la critique de Claude Fable 5.2 (tour 2) ; vérifiés par
`lake build` et `#print axioms` dans la CI. Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Finset
open scoped ArithmeticFunction.vonMangoldt

/-- `racines X d = {x ∈ [3, X] : d ∣ x² − 2}` ; son cardinal est `N_X(d)`. -/
def racines (X d : ℕ) : Finset ℕ := (Icc 3 X).filter (fun x => d ∣ x ^ 2 - 2)

lemma mem_racines {X d x : ℕ} : x ∈ racines X d ↔ (3 ≤ x ∧ x ≤ X) ∧ d ∣ x ^ 2 - 2 := by
  simp only [racines, Finset.mem_filter, Finset.mem_Icc]

/-! ### Comptage dans une classe de congruence -/

/-- Une partie de `[0, X]` dont les éléments sont deux à deux congrus modulo `m` a au plus
`⌊X/m⌋ + 1` éléments (`x ↦ ⌊x/m⌋` y est injective). -/
lemma card_le_of_modEq {m X : ℕ} {T : Finset ℕ} (hX : ∀ x ∈ T, x ≤ X)
    (h : ∀ x ∈ T, ∀ y ∈ T, x ≡ y [MOD m]) : T.card ≤ X / m + 1 := by
  have hinj : Set.InjOn (fun x : ℕ => x / m) (T : Set ℕ) := by
    intro x hx y hy hxy
    have h1 : x % m = y % m := h x hx y hy
    have h2 : x / m = y / m := hxy
    calc x = m * (x / m) + x % m := (Nat.div_add_mod x m).symm
      _ = m * (y / m) + y % m := by rw [h1, h2]
      _ = y := Nat.div_add_mod y m
  have hmaps : ∀ x ∈ T, x / m ∈ range (X / m + 1) := fun x hx =>
    mem_range.mpr (Nat.lt_add_one_of_le (Nat.div_le_div_right (hX x hx)))
  have hcard : T.card ≤ (range (X / m + 1)).card :=
    card_le_card_of_injOn (fun x => x / m) (fun x hx => hmaps x hx) hinj
  rwa [card_range] at hcard

/-! ### Faits locaux sur `x² − 2` -/

/-- `4 ∤ x² − 2` : un carré est `≡ 0` ou `1` modulo `4`. -/
lemma not_four_dvd_sq_sub_two {x : ℕ} (hx : 2 ≤ x) : ¬ 4 ∣ x ^ 2 - 2 := by
  have hx2 : 4 ≤ x ^ 2 := by nlinarith
  have hmod : x ^ 2 % 4 = 0 ∨ x ^ 2 % 4 = 1 := by
    have hr : x % 4 < 4 := Nat.mod_lt _ (by norm_num)
    rw [Nat.pow_mod]
    generalize x % 4 = r at hr ⊢
    interval_cases r <;> first | decide | simp
  omega

/-- Si `x² − 2` est pair, `x` est pair. -/
lemma two_dvd_of_two_dvd_sq_sub_two {x : ℕ} (hx : 2 ≤ x) (h : 2 ∣ x ^ 2 - 2) : 2 ∣ x := by
  have hx2 : 2 ≤ x ^ 2 := by nlinarith
  have hmod : x ^ 2 % 2 = x % 2 := by
    have hr : x % 2 < 2 := Nat.mod_lt _ (by norm_num)
    rw [Nat.pow_mod]
    generalize x % 2 = r at hr ⊢
    interval_cases r <;> first | decide | simp
  omega

/-- Pour `x ≥ 2`, `q ∣ x² − 2` équivaut à `x² ≡ 2 (mod q)`. -/
lemma dvd_sq_sub_two_iff {q x : ℕ} (hx : 2 ≤ x) : q ∣ x ^ 2 - 2 ↔ x ^ 2 ≡ 2 [MOD q] := by
  have hx2 : 2 ≤ x ^ 2 := by nlinarith
  rw [Nat.ModEq.comm, Nat.modEq_iff_dvd' hx2]

/-- Un premier impair qui divise `x² − 2` est `≡ ±1 (mod 8)` : `2` est un carré modulo `p`
(`ZMod.exists_sq_eq_two_iff`). -/
lemma mod_eight_of_dvd {p x : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hx : 2 ≤ x)
    (h : p ∣ x ^ 2 - 2) : p % 8 = 1 ∨ p % 8 = 7 := by
  haveI := Fact.mk hp
  have hx2 : 2 ≤ x ^ 2 := by nlinarith
  have h0 : ((x ^ 2 - 2 : ℕ) : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr h
  rw [Nat.cast_sub hx2] at h0
  push_cast at h0
  have hsq : IsSquare (2 : ZMod p) := ⟨(x : ZMod p), by linear_combination -h0⟩
  exact (ZMod.exists_sq_eq_two_iff hp2).mp hsq

/-- `χ₈(p) = 1` si `p ≡ ±1 (mod 8)`. -/
lemma chi_eq_one_of_mod_eight {p : ℕ} (h : p % 8 = 1 ∨ p % 8 = 7) : chi p = 1 := by
  have h2 : ¬ p % 2 = 0 := by omega
  rw [chi_eq, if_neg h2, if_pos h]

/-- Si `p` est un premier impair et si `p^j` divise `x² − 2` et `y² − 2`, alors
`x ≡ y (mod p^j)` ou `p^j ∣ x + y` : `p^j` divise `(y − x)(y + x)`, et `p` ne peut diviser les
deux facteurs (sinon `p ∣ 2y`, donc `p ∣ y`, puis `p ∣ 2`). -/
lemma modEq_or_dvd_add {p j x y : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (hx : 2 ≤ x) (hy : 2 ≤ y)
    (hxd : p ^ j ∣ x ^ 2 - 2) (hyd : p ^ j ∣ y ^ 2 - 2) :
    x ≡ y [MOD p ^ j] ∨ p ^ j ∣ x + y := by
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · left
    rw [pow_zero]
    exact Nat.modEq_one
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hx2 : 2 ≤ x ^ 2 := by nlinarith
  have hy2 : 2 ≤ y ^ 2 := by nlinarith
  have hxZ : (p : ℤ) ^ j ∣ (x : ℤ) ^ 2 - 2 := by
    have h := Int.natCast_dvd_natCast.mpr hxd
    rw [Nat.cast_sub hx2] at h
    push_cast at h
    exact h
  have hyZ : (p : ℤ) ^ j ∣ (y : ℤ) ^ 2 - 2 := by
    have h := Int.natCast_dvd_natCast.mpr hyd
    rw [Nat.cast_sub hy2] at h
    push_cast at h
    exact h
  have hprod : (p : ℤ) ^ j ∣ ((y : ℤ) - x) * ((y : ℤ) + x) := by
    have h := dvd_sub hyZ hxZ
    have e : ((y : ℤ) ^ 2 - 2) - ((x : ℤ) ^ 2 - 2) = ((y : ℤ) - x) * ((y : ℤ) + x) := by ring
    rwa [e] at h
  by_cases hadd : (p : ℤ) ∣ (y : ℤ) + x
  · -- `p` ne divise pas `y − x`
    have hsub : ¬ (p : ℤ) ∣ (y : ℤ) - x := by
      intro hsub
      have h2y : (p : ℤ) ∣ 2 * (y : ℤ) := by
        have h := dvd_add hadd hsub
        have e : ((y : ℤ) + x) + ((y : ℤ) - x) = 2 * (y : ℤ) := by ring
        rwa [e] at h
      have hp1 : (p : ℤ) ∣ (y : ℤ) ^ 2 - 2 := dvd_trans (dvd_pow_self (p : ℤ) hj.ne') hyZ
      have hpd2 : (p : ℤ) ∣ 2 := by
        rcases hpZ.dvd_or_dvd h2y with h | h
        · exact h
        · have h3 : (p : ℤ) ∣ (y : ℤ) ^ 2 := dvd_pow h two_ne_zero
          have h4 := dvd_sub h3 hp1
          rwa [sub_sub_cancel] at h4
      have hpd2' : p ∣ 2 := by exact_mod_cast hpd2
      exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp hpd2')
    right
    have h := hpZ.pow_dvd_of_dvd_mul_left j hsub hprod
    have h' : ((p ^ j : ℕ) : ℤ) ∣ ((x + y : ℕ) : ℤ) := by
      push_cast
      rw [add_comm]
      exact h
    exact Int.natCast_dvd_natCast.mp h'
  · left
    have h := hpZ.pow_dvd_of_dvd_mul_right j hadd hprod
    exact Nat.modEq_iff_dvd.mpr (by push_cast; exact h)

/-! ### Comptage des racines -/

/-- `N_X(p^j) ≤ 2 (⌊X/p^j⌋ + 1)` pour `p` premier impair : les racines `≡ x₀` d'une part, les
autres (qui vérifient `p^j ∣ x + x₀`) d'autre part, sont deux à deux congrues modulo `p^j`. -/
lemma card_racines_pow_le {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (X j : ℕ) :
    (racines X (p ^ j)).card ≤ 2 * (X / p ^ j + 1) := by
  rcases (racines X (p ^ j)).eq_empty_or_nonempty with h | ⟨x₀, hx₀⟩
  · rw [h, card_empty]
    exact Nat.zero_le _
  have hx₀' := mem_racines.mp hx₀
  have h2x₀ : 2 ≤ x₀ := by have := hx₀'.1.1; omega
  have hle : ∀ x ∈ racines X (p ^ j), x ≤ X := fun x hx => (mem_racines.mp hx).1.2
  have h₁ : ((racines X (p ^ j)).filter (fun x => x % p ^ j = x₀ % p ^ j)).card
      ≤ X / p ^ j + 1 := by
    refine card_le_of_modEq (fun x hx => hle x (mem_filter.mp hx).1) ?_
    intro x hx y hy
    have hx' := (mem_filter.mp hx).2
    have hy' := (mem_filter.mp hy).2
    show x % p ^ j = y % p ^ j
    rw [hx', hy']
  have h₂ : ((racines X (p ^ j)).filter (fun x => ¬ x % p ^ j = x₀ % p ^ j)).card
      ≤ X / p ^ j + 1 := by
    refine card_le_of_modEq (fun x hx => hle x (mem_filter.mp hx).1) ?_
    have hadd : ∀ x ∈ (racines X (p ^ j)).filter (fun x => ¬ x % p ^ j = x₀ % p ^ j),
        x + x₀ ≡ 0 [MOD p ^ j] := by
      intro x hx
      obtain ⟨hxR, hxne⟩ := mem_filter.mp hx
      have hxR' := mem_racines.mp hxR
      have h2x : 2 ≤ x := by have := hxR'.1.1; omega
      rcases modEq_or_dvd_add hp hp2 h2x h2x₀ hxR'.2 hx₀'.2 with h | h
      · exact (hxne h).elim
      · exact Nat.modEq_zero_iff_dvd.mpr h
    intro x hx y hy
    exact Nat.ModEq.add_right_cancel' x₀ ((hadd x hx).trans (hadd y hy).symm)
  calc (racines X (p ^ j)).card
      = ((racines X (p ^ j)).filter (fun x => x % p ^ j = x₀ % p ^ j)).card
        + ((racines X (p ^ j)).filter (fun x => ¬ x % p ^ j = x₀ % p ^ j)).card :=
        (card_filter_add_card_filter_not _).symm
    _ ≤ (X / p ^ j + 1) + (X / p ^ j + 1) := add_le_add h₁ h₂
    _ = 2 * (X / p ^ j + 1) := (two_mul _).symm

/-- `N_X(2) ≤ ⌊X/2⌋ + 1` : les racines sont paires. -/
lemma card_racines_two_le (X : ℕ) : (racines X 2).card ≤ X / 2 + 1 := by
  refine card_le_of_modEq (fun x hx => (mem_racines.mp hx).1.2) ?_
  intro x hx y hy
  have hx' := mem_racines.mp hx
  have hy' := mem_racines.mp hy
  have h3x := hx'.1.1
  have h3y := hy'.1.1
  have h2x : 2 ∣ x := two_dvd_of_two_dvd_sq_sub_two (by omega) hx'.2
  have h2y : 2 ∣ y := two_dvd_of_two_dvd_sq_sub_two (by omega) hy'.2
  show x % 2 = y % 2
  omega

/-- `N_X(2^j) = 0` pour `j ≥ 2`, car `4 ∤ x² − 2`. -/
lemma card_racines_two_pow {X j : ℕ} (hj : 2 ≤ j) : (racines X (2 ^ j)).card = 0 := by
  rw [Finset.card_eq_zero]
  refine Finset.eq_empty_of_forall_notMem fun x hx => ?_
  have hx' := mem_racines.mp hx
  have h3x := hx'.1.1
  have h4 : 4 ∣ 2 ^ j := by
    have h := Nat.pow_dvd_pow 2 hj
    rwa [show (2 : ℕ) ^ 2 = 4 by norm_num] at h
  exact not_four_dvd_sq_sub_two (by omega) (dvd_trans h4 hx'.2)

/-- `N_X(d) ≤ 2 (⌊X/d⌋ + 1)` pour toute puissance de premier `d`. -/
lemma card_racines_le {d : ℕ} (hd : IsPrimePow d) (X : ℕ) :
    (racines X d).card ≤ 2 * (X / d + 1) := by
  obtain ⟨p, k, hp, hk, rfl⟩ := (isPrimePow_nat_iff d).mp hd
  by_cases hp2 : p = 2
  · subst hp2
    rcases Nat.lt_or_ge k 2 with hk2 | hk2
    · have hk1 : k = 1 := by omega
      subst hk1
      rw [pow_one]
      have := card_racines_two_le X
      omega
    · rw [card_racines_two_pow hk2]
      exact Nat.zero_le _
  · exact card_racines_pow_le hp hp2 X k

/-- `N_X(d) ≤ 2` pour toute puissance de premier `d > X`. -/
lemma card_racines_le_two {d X : ℕ} (hd : IsPrimePow d) (hX : X < d) :
    (racines X d).card ≤ 2 := by
  have h := card_racines_le hd X
  rw [Nat.div_eq_of_lt hX] at h
  omega

/-! ### Majoration locale -/

/-- **Majoration locale** : `Λ(d) N_X(d) ≤ (1 + χ₈(d)) Λ(d) (X/d + 1)` pour tout `d`.
Si `d = p^k` a une racine, alors soit `d = 2` (`χ₈(2) = 0`, `N_X(2) ≤ X/2 + 1`), soit `p` est
impair, `p ≡ ±1 (mod 8)`, `χ₈(d) = 1` et `N_X(d) ≤ 2 (X/d + 1)`. -/
lemma vonMangoldt_mul_card_racines_le (X d : ℕ) :
    Λ d * (racines X d).card ≤ (1 + chi d) * Λ d * ((X : ℝ) / d + 1) := by
  by_cases hpp : IsPrimePow d
  swap
  · rw [ArithmeticFunction.vonMangoldt_eq_zero_iff.mpr hpp]
    simp
  obtain ⟨p, k, hp, hk, rfl⟩ := (isPrimePow_nat_iff d).mp hpp
  have hΛ : 0 ≤ Λ (p ^ k) := ArithmeticFunction.vonMangoldt_nonneg
  have hchi : 0 ≤ 1 + chi (p ^ k) := by linarith [(abs_le.mp (abs_chi_le_one (p ^ k))).1]
  have hXd : 0 ≤ (X : ℝ) / ((p ^ k : ℕ) : ℝ) + 1 := by positivity
  rcases Nat.eq_zero_or_pos (racines X (p ^ k)).card with h0 | hpos
  · rw [h0, Nat.cast_zero, mul_zero]
    exact mul_nonneg (mul_nonneg hchi hΛ) hXd
  obtain ⟨x₀, hx₀⟩ := Finset.card_pos.mp hpos
  have hx₀' := mem_racines.mp hx₀
  have h2x₀ : 2 ≤ x₀ := by have := hx₀'.1.1; omega
  by_cases hp2 : p = 2
  · subst hp2
    have hk1 : k = 1 := by
      by_contra hk1
      have hk2 : 2 ≤ k := by omega
      have h0 := card_racines_two_pow (X := X) hk2
      omega
    subst hk1
    simp only [pow_one] at hΛ ⊢
    have hc : chi 2 = 0 := by
      rw [chi_eq, if_pos (by norm_num : (2 : ℕ) % 2 = 0)]
    have h1 : ((racines X 2).card : ℝ) ≤ ((X / 2 : ℕ) : ℝ) + 1 := by
      exact_mod_cast card_racines_two_le X
    have h2 : ((X / 2 : ℕ) : ℝ) ≤ (X : ℝ) / ((2 : ℕ) : ℝ) := Nat.cast_div_le
    have h3 : ((racines X 2).card : ℝ) ≤ (X : ℝ) / ((2 : ℕ) : ℝ) + 1 := by linarith
    rw [hc]
    calc Λ 2 * ((racines X 2).card : ℝ) ≤ Λ 2 * ((X : ℝ) / ((2 : ℕ) : ℝ) + 1) :=
          mul_le_mul_of_nonneg_left h3 hΛ
      _ = (1 + 0) * Λ 2 * ((X : ℝ) / ((2 : ℕ) : ℝ) + 1) := by ring
  · have hpdvd : p ∣ x₀ ^ 2 - 2 := dvd_trans (dvd_pow_self p hk.ne') hx₀'.2
    have hchi1 : chi (p ^ k) = 1 := by
      rw [chi_pow, chi_eq_one_of_mod_eight (mod_eight_of_dvd hp hp2 h2x₀ hpdvd), one_pow]
    have h1 : ((racines X (p ^ k)).card : ℝ) ≤ 2 * (((X / p ^ k : ℕ) : ℝ) + 1) := by
      exact_mod_cast card_racines_pow_le hp hp2 X k
    have h2 : ((X / p ^ k : ℕ) : ℝ) ≤ (X : ℝ) / ((p ^ k : ℕ) : ℝ) := Nat.cast_div_le
    have h3 : ((racines X (p ^ k)).card : ℝ) ≤ 2 * ((X : ℝ) / ((p ^ k : ℕ) : ℝ) + 1) := by
      linarith
    rw [hchi1]
    calc Λ (p ^ k) * ((racines X (p ^ k)).card : ℝ)
        ≤ Λ (p ^ k) * (2 * ((X : ℝ) / ((p ^ k : ℕ) : ℝ) + 1)) :=
          mul_le_mul_of_nonneg_left h3 hΛ
      _ = (1 + 1) * Λ (p ^ k) * ((X : ℝ) / ((p ^ k : ℕ) : ℝ) + 1) := by ring

/-! ### Deux racines modulo `q ≡ ±1 (mod 8)` (pour le crible) -/

/-- Si `q ≡ ±1 (mod 8)` est premier, `2` a deux racines carrées distinctes `±s` modulo `q`, donc
au plus `q − 2` résidus `r ∈ [0, q)` vérifient `r² ≢ 2 (mod q)`. -/
lemma card_non_racines_le {q : ℕ} (hq : q.Prime) (hq8 : q % 8 = 1 ∨ q % 8 = 7) :
    ((range q).filter (fun r => ¬ r ^ 2 ≡ 2 [MOD q])).card ≤ q - 2 := by
  have hq2 : q ≠ 2 := by
    rintro rfl
    omega
  haveI := Fact.mk hq
  obtain ⟨s, hs⟩ := (ZMod.exists_sq_eq_two_iff hq2).mpr hq8
  -- les deux racines `s.val` et `(-s).val`
  have ha : s.val ^ 2 ≡ 2 [MOD q] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    push_cast
    rw [ZMod.natCast_zmod_val, sq]
    exact hs.symm
  have hb : (-s).val ^ 2 ≡ 2 [MOD q] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    push_cast
    rw [ZMod.natCast_zmod_val, neg_sq, sq]
    exact hs.symm
  have hab : s.val ≠ (-s).val := by
    intro h
    have hss : s = -s := ZMod.val_injective q h
    have h4 : ((4 : ℕ) : ZMod q) = 0 := by
      push_cast
      linear_combination 2 * hs + s * hss
    have hdvd : q ∣ 4 := (ZMod.natCast_eq_zero_iff 4 q).mp h4
    have hq4 := Nat.le_of_dvd (by norm_num) hdvd
    have hq2' := hq.two_le
    omega
  have hsub : (range q).filter (fun r => ¬ r ^ 2 ≡ 2 [MOD q]) ⊆
      ((range q).erase s.val).erase (-s).val := by
    intro r hr
    rw [mem_filter] at hr
    rw [mem_erase, mem_erase]
    refine ⟨?_, ?_, hr.1⟩
    · rintro rfl
      exact hr.2 hb
    · rintro rfl
      exact hr.2 ha
  have hmem_a : s.val ∈ range q := mem_range.mpr (ZMod.val_lt s)
  have hmem_b : (-s).val ∈ (range q).erase s.val :=
    mem_erase.mpr ⟨Ne.symm hab, mem_range.mpr (ZMod.val_lt (-s))⟩
  calc ((range q).filter (fun r => ¬ r ^ 2 ≡ 2 [MOD q])).card
      ≤ (((range q).erase s.val).erase (-s).val).card := card_le_card hsub
    _ = q - 2 := by
      rw [card_erase_of_mem hmem_b, card_erase_of_mem hmem_a, card_range]
      omega

end Erdos372Projet
