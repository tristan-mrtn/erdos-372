import FormalConjectures.ErdosProblems.«372»
import Erdos372.Lemme6
import Erdos372.Lemme8

/-!
# Piste A : `erdos_372` sous l'hypothèse de Maynard (preuve de Kim, 2020)

Assemblage :
1. le lemme 6 donne `k` entiers `0 < a_1 < … < a_k` dont les différences divisent les termes ;
2. `M = ∏_{x ∈ s} ∏_{y ∈ s} (y / (y - x) + 1)` (facteur `1` quand `y ≤ x`) ;
3. l'hypothèse de Maynard, appliquée aux formes `a_i * M * r + 1`, donne une infinité de `r`
   pour lesquels deux formes sont premières ;
4. le lemme 8 transforme chacun de ces `r` (assez grand) en un `n ≥ r` qui convient.

Usage de l'IA : énoncés et preuves rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application), vérifiés par `lake build` et `#print axioms`, relus par
Tristan Martin. Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Nat

/-- **Hypothèse de la piste A** (conséquence du théorème de Maynard sur les formes linéaires) :
il existe `k` tel que, pour tous entiers `0 < a_1 < … < a_k`, une infinité de `r` rendent
premières au moins deux des formes `a_i * r + 1`.
Ces formes sont admissibles : `r = 0` donne `1` partout, donc aucun premier ne divise toujours
leur produit. Source : Maynard, *Dense clusters of primes in subsets* (2016), théorème 3.1,
qui autorise des pentes différentes ; déduction détaillée dans `docs/etat-de-l-art.md`. -/
def HypMaynard : Prop :=
  ∃ k : ℕ, ∀ a : Fin k → ℕ, StrictMono a → (∀ i, 0 < a i) →
    {r : ℕ | ∃ i j, i ≠ j ∧ (a i * r + 1).Prime ∧ (a j * r + 1).Prime}.Infinite

/-- Un couple `x < y` de `s` et un `r` assez grand rendant premières `x * M * r + 1` et
`y * M * r + 1` donnent un `n ≥ r` avec `P(n) > P(n+1) > P(n+2)`. -/
lemma existe_n {s : Finset ℕ} (hpos : ∀ a ∈ s, 0 < a) (hdiv : DiffDivise s) {M : ℕ}
    (hMpos : 0 < M) (hM : ∀ x ∈ s, ∀ y ∈ s, y / (y - x) + 1 ∣ M)
    {x y r : ℕ} (hx : x ∈ s) (hy : y ∈ s) (hxy : x < y) (hr : s.sup id < r)
    (hp : (x * M * r + 1).Prime) (hq : (y * M * r + 1).Prime) :
    ∃ n, r ≤ n ∧ maxPrimeFac n > maxPrimeFac (n + 1) ∧
      maxPrimeFac (n + 1) > maxPrimeFac (n + 2) := by
  have hyr : y < r := lt_of_le_of_lt (Finset.le_sup (f := id) hy) hr
  obtain ⟨h1, h2, h3⟩ :=
    lemme8 (hpos x hx) hxy (hdiv x hx y hy hxy) (hM x hx y hy) hMpos hyr hp hq rfl
  exact ⟨_, h3, h1, h2⟩

/-- **Objectif de la piste A** : l'hypothèse de Maynard implique `erdos_372`. -/
theorem erdos_372_of_maynard (h : HypMaynard) :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite := by
  obtain ⟨k, hk⟩ := h
  obtain ⟨s, hcard, hpos, hdiv⟩ := lemme6 k
  set M := ∏ x ∈ s, ∏ y ∈ s, (y / (y - x) + 1) with hM_def
  have hMpos : 0 < M := Finset.prod_pos fun _ _ => Finset.prod_pos fun _ _ => Nat.succ_pos _
  have hM : ∀ x ∈ s, ∀ y ∈ s, y / (y - x) + 1 ∣ M := fun x hx y hy =>
    (Finset.dvd_prod_of_mem (fun y => y / (y - x) + 1) hy).trans
      (Finset.dvd_prod_of_mem (fun x => ∏ y ∈ s, (y / (y - x) + 1)) hx)
  set e := s.orderEmbOfFin hcard
  have he : ∀ i, e i ∈ s := fun i => s.orderEmbOfFin_mem hcard i
  have hR := hk (fun i => e i * M)
    (fun i j hij => Nat.mul_lt_mul_of_pos_right (e.strictMono hij) hMpos)
    (fun i => Nat.mul_pos (hpos _ (he i)) hMpos)
  apply Set.infinite_of_not_bddAbove
  rintro ⟨N, hN⟩
  obtain ⟨r, ⟨i, j, hij, hpi, hpj⟩, hr⟩ := hR.exists_gt (max N (s.sup id))
  have hrN : N < r := lt_of_le_of_lt (le_max_left _ _) hr
  have hrs : s.sup id < r := lt_of_le_of_lt (le_max_right _ _) hr
  -- On range les deux formes premières dans l'ordre croissant.
  obtain ⟨n, hrn, h1, h2⟩ : ∃ n, r ≤ n ∧ maxPrimeFac n > maxPrimeFac (n + 1) ∧
      maxPrimeFac (n + 1) > maxPrimeFac (n + 2) := by
    rcases lt_or_gt_of_ne hij with hlt | hlt
    · exact existe_n hpos hdiv hMpos hM (he i) (he j) (e.strictMono hlt) hrs hpi hpj
    · exact existe_n hpos hdiv hMpos hM (he j) (he i) (e.strictMono hlt) hrs hpj hpi
  have hnN := @hN n ⟨h1, h2⟩
  omega

/-- Contrôle : le théorème prouvé a exactement l'énoncé `Erdos372.erdos_372` de
formal-conjectures (seul son type est utilisé, pas sa preuve en `sorry`). -/
theorem erdos_372_of_maynard_enonce_officiel (h : HypMaynard) : type_of% Erdos372.erdos_372 :=
  erdos_372_of_maynard h

end Erdos372Projet
