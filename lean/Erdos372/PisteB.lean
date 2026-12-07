import FormalConjectures.ErdosProblems.«372»
import FormalConjecturesForMathlib.Data.Nat.MaxPrimeFac
import Mathlib

/-!
# Piste B, étape 1 : famille `n = x² − 2`, cœur combinatoire et réduction

Avec `n = x² − 2`, on a `n + 1 = (x − 1)(x + 1)` et `n + 2 = x²`, donc
`P(n + 1) = max(P(x − 1), P(x + 1)) ≤ x + 1` et `P(n + 2) = P(x)`.

* **Lemme du triplet** : si `x ≥ 3` n'est pas un *pic* (`P(x) > P(x − 1)` et `P(x) > P(x + 1)`)
  et si `P(x² − 2) > x + 1`, alors `P(n) > P(n + 1) > P(n + 2)`.
* **Pics jamais voisins** : `x` et `x + 1` ne sont jamais tous deux des pics. Une partie de
  `[3, X]` de plus de `X / 2` éléments contient donc un `x` qui n'est pas un pic.
* **Réduction** : l'hypothèse `HypDensite` (pour une infinité de `X`, plus de la moitié des
  `x ∈ [3, X]` ont `P(x² − 2) > X + 1`) implique `erdos_372`.

`HypDensite` est la partie analytique de la preuve proposée par Fable au tour 1 (Tchebychev sur
`∏ (x² − 2)`, Mertens pour les premiers `≡ ±1 (mod 8)`, puis un argument de second moment ou de
cofacteurs). Sa preuve en Lean est l'étape suivante ; ici elle est un argument du théorème, pas
un axiome. La famille `x² − 2` est celle de Balog (2001).

Usage de l'IA : énoncés et preuves rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application) d'après les réponses de Claude Fable 5.2 au tour 1 ; vérifiés par
`lake build` et `#print axioms` dans la CI. Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Nat

/-- `x` est un *pic* de `P` : `P(x)` dépasse strictement `P(x − 1)` et `P(x + 1)`. -/
def EstPic (x : ℕ) : Prop :=
  maxPrimeFac (x - 1) < maxPrimeFac x ∧ maxPrimeFac (x + 1) < maxPrimeFac x

/-- Deux entiers consécutifs `≥ 2` n'ont jamais le même plus grand facteur premier. -/
lemma maxPrimeFac_ne_succ {m : ℕ} (hm : 2 ≤ m) : maxPrimeFac m ≠ maxPrimeFac (m + 1) := by
  intro h
  have hp : (maxPrimeFac m).Prime := prime_maxPrimeFac_of_one_lt m (by omega)
  have h1 : maxPrimeFac m ∣ m := maxPrimeFac_dvd
  have h2 : maxPrimeFac m ∣ m + 1 := by
    rw [h]
    exact maxPrimeFac_dvd
  have h3 : maxPrimeFac m ∣ 1 := by
    first
    | exact (Nat.dvd_add_right h1).mp h2
    | exact (Nat.dvd_add_iff_right h1).mpr h2
    | simpa using Nat.dvd_sub' h2 h1
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)

/-- Deux entiers consécutifs ne sont jamais tous deux des pics. -/
lemma pas_deux_pics_consecutifs (x : ℕ) : ¬ (EstPic x ∧ EstPic (x + 1)) := by
  intro h
  simp only [EstPic] at h
  obtain ⟨⟨_, h1⟩, ⟨h2, _⟩⟩ := h
  have h2' : maxPrimeFac x < maxPrimeFac (x + 1) := by simpa using h2
  exact lt_asymm h1 h2'

/-- **Lemme du triplet.** Si `x ≥ 3` n'est pas un pic et si `x² − 2` a un facteur premier
`> x + 1`, alors `n = x² − 2` vérifie `P(n) > P(n + 1) > P(n + 2)`. -/
theorem triplet {x : ℕ} (hx : 3 ≤ x) (hpic : ¬ EstPic x)
    (hgrand : x + 1 < maxPrimeFac (x ^ 2 - 2)) :
    maxPrimeFac (x ^ 2 - 2) > maxPrimeFac (x ^ 2 - 2 + 1) ∧
      maxPrimeFac (x ^ 2 - 2 + 1) > maxPrimeFac (x ^ 2 - 2 + 2) := by
  have h1 : 1 ≤ x := by omega
  have h2 : 2 ≤ x ^ 2 := by
    first
    | nlinarith
    | (have h9 := Nat.pow_le_pow_left hx 2; norm_num at h9; omega)
  have e1 : x ^ 2 - 2 + 1 = (x - 1) * (x + 1) := by
    zify [h1, h2]
    ring
  have e2 : x ^ 2 - 2 + 2 = x ^ 2 := Nat.sub_add_cancel h2
  have hP1 : maxPrimeFac (x ^ 2 - 2 + 1) = max (maxPrimeFac (x - 1)) (maxPrimeFac (x + 1)) := by
    rw [e1]
    exact maxPrimeFac_mul (by omega) (by omega)
  have hP2 : maxPrimeFac (x ^ 2 - 2 + 2) = maxPrimeFac x := by
    rw [e2]
    exact maxPrimeFac_pow (by norm_num) x
  have hne1 : maxPrimeFac (x - 1) ≠ maxPrimeFac x := by
    have h := maxPrimeFac_ne_succ (m := x - 1) (by omega)
    rwa [Nat.sub_add_cancel h1] at h
  have hne2 : maxPrimeFac x ≠ maxPrimeFac (x + 1) := maxPrimeFac_ne_succ (by omega)
  simp only [EstPic, not_and_or, not_lt] at hpic
  constructor
  · rw [hP1]
    have hle1 : maxPrimeFac (x - 1) ≤ x + 1 := le_trans maxPrimeFac_le (by omega)
    have hle2 : maxPrimeFac (x + 1) ≤ x + 1 := maxPrimeFac_le
    exact lt_of_le_of_lt (max_le hle1 hle2) hgrand
  · rw [hP1, hP2]
    rcases hpic with h | h
    · exact lt_of_lt_of_le (lt_of_le_of_ne h (Ne.symm hne1)) (le_max_left _ _)
    · exact lt_of_lt_of_le (lt_of_le_of_ne h hne2) (le_max_right _ _)

/-- Une partie de `[3, X]` de plus de `X / 2` éléments contient un entier qui n'est pas un pic :
sinon `x ↦ x / 2` serait injective sur cette partie (deux pics ne sont jamais voisins), à valeurs
dans `[1, X / 2]`. -/
lemma existe_non_pic {A : Finset ℕ} {X : ℕ} (hA : ∀ x ∈ A, 3 ≤ x ∧ x ≤ X)
    (hcard : X < 2 * A.card) : ∃ x ∈ A, ¬ EstPic x := by
  by_contra hcon
  push_neg at hcon
  have hmaps : ∀ x ∈ A, x / 2 ∈ Finset.Icc 1 (X / 2) := by
    intro x hx
    have hx' := hA x hx
    rw [Finset.mem_Icc]
    omega
  have hinj : Set.InjOn (fun x => x / 2) (A : Set ℕ) := by
    intro a ha b hb hab
    have hab' : a / 2 = b / 2 := hab
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · have hb' : b = a + 1 := by omega
      subst hb'
      exact pas_deux_pics_consecutifs a ⟨hcon a ha, hcon (a + 1) hb⟩
    · have ha' : a = b + 1 := by omega
      subst ha'
      exact pas_deux_pics_consecutifs b ⟨hcon b hb, hcon (b + 1) ha⟩
  have hle : A.card ≤ (Finset.Icc 1 (X / 2)).card := by
    first
    | exact Finset.card_le_card_of_injOn (fun x => x / 2) (fun x hx => hmaps x hx) hinj
    | exact Finset.card_le_card_of_inj_on (fun x => x / 2) (fun x hx => hmaps x hx) hinj
  rw [Nat.card_Icc] at hle
  omega

/-- **Hypothèse analytique de la piste B** : pour une infinité de `X`, plus de la moitié des
entiers `x ∈ [3, X]` ont un facteur premier de `x² − 2` plus grand que `X + 1`.
Numériquement, la proportion vaut environ `0,70` pour `X` de `10³` à `10⁶`
(`scripts/verifie_m2_moins_2.py`). -/
def HypDensite : Prop :=
  ∀ N : ℕ, ∃ X ≥ N,
    X < 2 * ((Finset.Icc 3 X).filter (fun x => X + 1 < maxPrimeFac (x ^ 2 - 2))).card

/-- **Réduction de la piste B** : `HypDensite` implique `erdos_372`. -/
theorem erdos_372_of_densite (h : HypDensite) :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite := by
  apply Set.infinite_of_not_bddAbove
  rintro ⟨N, hN⟩
  obtain ⟨X, hXN, hX⟩ := h N
  obtain ⟨x, hxA, hxpic⟩ := existe_non_pic
    (A := (Finset.Icc 3 X).filter (fun x => X + 1 < maxPrimeFac (x ^ 2 - 2))) (X := X)
    (fun x hx => by
      rw [Finset.mem_filter, Finset.mem_Icc] at hx
      exact hx.1) hX
  rw [Finset.mem_filter, Finset.mem_Icc] at hxA
  obtain ⟨⟨hx3, hxX⟩, hgrand⟩ := hxA
  have ht := triplet hx3 hxpic (by omega)
  have hle : x ^ 2 - 2 ≤ N := @hN (x ^ 2 - 2) ht
  have hPle : maxPrimeFac (x ^ 2 - 2) ≤ x ^ 2 - 2 := maxPrimeFac_le
  omega

/-- Contrôle : le théorème a exactement l'énoncé `Erdos372.erdos_372` de formal-conjectures
(seul son type est utilisé, pas sa preuve en `sorry`). -/
theorem erdos_372_of_densite_enonce_officiel (h : HypDensite) : type_of% Erdos372.erdos_372 :=
  erdos_372_of_densite h

end Erdos372Projet
