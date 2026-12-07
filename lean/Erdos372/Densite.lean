import Mathlib
import Erdos372.PisteB
import Erdos372.Crible
import Erdos372.Tchebychev
import Erdos372.Blocs

/-!
# Piste B, étape 3e : `HypDensite`, puis `erdos_372` sans hypothèse

Assemblage des étapes 3a à 3d. Soit `C` la constante de (★) (`etoile`), `D = 12 C + 12`, et `S`
un ensemble fini de premiers `q ≡ ±1 (mod 8)`, tous `> e^D`, avec `∑_{q ∈ S} 1/q ≥ 1`
(`exists_ensemble`). Pour `X` assez grand (`X ≥ max S`, `X ≥ 12 ∏_{q ∈ S} q`, `log X ≥ D/2`),
supposons `2 |A_X| ≤ X`, où `A_X = {x ∈ [3, X] : P(x² − 2) > X + 1}` :

* si un `q ∈ S` divise `x² − 2` pour `x ∈ A_X`, la partie lisse vérifie `sm X x ≥ log q > D`
  (`log_le_sm`) ;
* les autres `x ∈ [3, X]` sont au plus `X e^{−2} + ∏ q ≤ 5X/12` (crible, `card_crible_le_exp`) ;
* (★) donne alors `X log X − C X + D (|A_X| − 5X/12) ≤ 2 log X · |A_X|`, d'où `D ≤ 12 C` :
  contradiction.

D'où `HypDensite`, puis `erdos_372` sans hypothèse par la réduction de l'étape 1
(`erdos_372_of_densite`), y compris avec le type exact de `Erdos372.erdos_372`.

Vérification numérique préalable : `scripts/verifie_densite.py`.

Usage de l'IA : énoncés et preuves rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application), d'après la critique et le plan Lean de Claude Fable 5.2
(tour 2) ; vérifiés par `lake build` et `#print axioms` dans la CI. Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Finset

/-- `exp(−2) ≤ 1/3`, car `exp 2 ≥ 2 + 1`. -/
lemma exp_neg_two_le : Real.exp (-2) ≤ 1 / 3 := by
  have h2 : 3 ≤ Real.exp 2 := by
    have := Real.add_one_le_exp 2
    linarith
  have hprod : Real.exp (-2) * Real.exp 2 = 1 := by
    rw [← Real.exp_add]
    norm_num
  have hpos := Real.exp_pos (-2)
  have h3 := mul_le_mul_of_nonneg_left h2 hpos.le
  linarith

/-- **`HypDensite`** : pour une infinité de `X`, plus de la moitié des entiers `x ∈ [3, X]` ont
un facteur premier de `x² − 2` plus grand que `X + 1`. -/
theorem hypDensite : HypDensite := by
  obtain ⟨C, hC0, hstarC⟩ := etoile
  obtain ⟨D, hD⟩ : ∃ D : ℝ, D = 12 * C + 12 := ⟨_, rfl⟩
  have hD0 : 0 < D := by linarith
  obtain ⟨S, hS, hsumS⟩ := exists_ensemble ⌈Real.exp D⌉₊
  have hS' : ∀ q ∈ S, q.Prime ∧ (q % 8 = 1 ∨ q % 8 = 7) :=
    fun q hq => ⟨(hS q hq).1, (hS q hq).2.1⟩
  -- tout `q ∈ S` vérifie `log q > D`
  have hlogq : ∀ q ∈ S, D < Real.log q := by
    intro q hq
    have h1 := Nat.le_ceil (Real.exp D)
    have h2 : ((⌈Real.exp D⌉₊ : ℕ) : ℝ) < q := Nat.cast_lt.mpr (hS q hq).2.2
    have h3 : Real.exp D < q := lt_of_le_of_lt h1 h2
    have h4 := Real.log_lt_log (Real.exp_pos D) h3
    rwa [Real.log_exp] at h4
  unfold HypDensite
  intro N
  -- choix de `X`
  obtain ⟨X, hXN, hX3, hXS, hXQ, hXD⟩ : ∃ X : ℕ, N ≤ X ∧ 3 ≤ X ∧ (∀ q ∈ S, q ≤ X)
      ∧ 12 * (∏ q ∈ S, q) ≤ X ∧ Real.exp (D / 2) ≤ X := by
    refine ⟨N + 3 + S.sup id + 12 * (∏ q ∈ S, q) + ⌈Real.exp (D / 2)⌉₊, by omega, by omega,
      fun q hq => ?_, by omega, ?_⟩
    · have h : q ≤ S.sup id := Finset.le_sup (f := id) hq
      omega
    · have h1 := Nat.le_ceil (Real.exp (D / 2))
      have h2 : ((⌈Real.exp (D / 2)⌉₊ : ℕ) : ℝ)
          ≤ ((N + 3 + S.sup id + 12 * (∏ q ∈ S, q) + ⌈Real.exp (D / 2)⌉₊ : ℕ) : ℝ) :=
        Nat.cast_le.mpr (by omega)
      linarith
  refine ⟨X, hXN, ?_⟩
  show X < 2 * (ensA X).card
  by_contra hcon
  have hA : 2 * (ensA X).card ≤ X := not_lt.mp hcon
  have hX0 : (0 : ℝ) < X := by exact_mod_cast (show 0 < X by omega)
  have hlogX : D / 2 ≤ Real.log X := by
    have h := Real.log_le_log (Real.exp_pos _) hXD
    rwa [Real.log_exp] at h
  -- `A_X ⊆ A' ∪ E` : `A'` = ceux dont `x² − 2` a un diviseur dans `S`, `E` = l'ensemble du crible
  have hsub : ensA X ⊆ (ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2)
      ∪ (Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2) := by
    intro x hx
    rw [Finset.mem_union]
    by_cases h : ∃ q ∈ S, q ∣ x ^ 2 - 2
    · exact Or.inl (Finset.mem_filter.mpr ⟨hx, h⟩)
    · exact Or.inr (Finset.mem_filter.mpr
        ⟨(Finset.mem_filter.mp hx).1, fun q hq hdvd => h ⟨q, hq, hdvd⟩⟩)
  have hcardA : (ensA X).card ≤ ((ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2)).card
      + ((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card :=
    le_trans (Finset.card_le_card hsub) (Finset.card_union_le _ _)
  -- sur `A'`, la partie lisse dépasse `D`
  have hD_le : ∀ x ∈ (ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2), D ≤ sm X x := by
    intro x hx
    obtain ⟨hxA, q, hqS, hqd⟩ := Finset.mem_filter.mp hx
    have hx3 : 3 ≤ x := (Finset.mem_Icc.mp (Finset.mem_filter.mp hxA).1).1
    have hqX : q ≤ X + 1 := by
      have := hXS q hqS
      omega
    have hlog := log_le_sm (X := X) (by omega) (hS q hqS).1 hqX hqd
    linarith [hlogq q hqS]
  have hsum1 : D * (((ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2)).card : ℝ)
      ≤ ∑ x ∈ ensA X, sm X x := by
    have h1 : ∑ _x ∈ (ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2), D
        ≤ ∑ x ∈ (ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2), sm X x :=
      Finset.sum_le_sum hD_le
    rw [Finset.sum_const, nsmul_eq_mul] at h1
    have h2 : ∑ x ∈ (ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2), sm X x
        ≤ ∑ x ∈ ensA X, sm X x :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
        (fun x _ _ => sm_nonneg X x)
    linarith
  -- crible : `|E| ≤ X e^{−2} + ∏ q ≤ 5X/12`
  have hE := card_crible_le_exp S hS' X
  have hexpS : Real.exp (-2 * ∑ q ∈ S, 1 / (q : ℝ)) ≤ 1 / 3 :=
    le_trans (Real.exp_le_exp.mpr (by linarith)) exp_neg_two_le
  have hXe := mul_le_mul_of_nonneg_left hexpS hX0.le
  have hQ : (12 : ℝ) * ((∏ q ∈ S, q : ℕ) : ℝ) ≤ X := by exact_mod_cast hXQ
  -- inégalités dans `ℝ`
  have hstar := hstarC X hX3
  have hA' : (2 : ℝ) * ((ensA X).card : ℝ) ≤ X := by exact_mod_cast hA
  have hcardA' : ((ensA X).card : ℝ)
      ≤ (((ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2)).card : ℝ)
        + (((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card : ℝ) := by
    exact_mod_cast hcardA
  have h3 : D * (((ensA X).card : ℝ)
        - (((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card : ℝ))
      ≤ D * (((ensA X).filter (fun x => ∃ q ∈ S, q ∣ x ^ 2 - 2)).card : ℝ) :=
    mul_le_mul_of_nonneg_left (by linarith) hD0.le
  have h4 : (2 * Real.log X - D) * ((ensA X).card : ℝ) ≤ (2 * Real.log X - D) * ((X : ℝ) / 2) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  have h5 : D * (((Icc 3 X).filter (fun x => ∀ q ∈ S, ¬ q ∣ x ^ 2 - 2)).card : ℝ)
      ≤ D * (5 * (X : ℝ) / 12) :=
    mul_le_mul_of_nonneg_left (by linarith) hD0.le
  have hDX : D * X = (12 * C + 12) * X := by rw [hD]
  linarith

/-- **Erdős #372, sans hypothèse** : il existe une infinité d'entiers `n` tels que
`P(n) > P(n + 1) > P(n + 2)`, où `P` est le plus grand facteur premier. -/
theorem erdos_372 :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite :=
  erdos_372_of_densite hypDensite

/-- Le même théorème, avec exactement le type de `Erdos372.erdos_372` (formal-conjectures) : seul
son type est utilisé, pas sa preuve en `sorry`. -/
theorem erdos_372_enonce_officiel : type_of% Erdos372.erdos_372 :=
  erdos_372_of_densite_enonce_officiel hypDensite

end Erdos372Projet
