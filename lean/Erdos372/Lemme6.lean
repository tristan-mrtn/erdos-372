import Mathlib

/-!
# Lemme 6 de Kim (2020) : suites dont les différences divisent les termes

Pour tout `k`, il existe `k` entiers strictement positifs tels que, pour deux d'entre eux
`x < y`, la différence `y - x` divise `x`.

Construction : on part de `∅` et on itère `s ↦ {P} ∪ {a + P : a ∈ s}` avec `P = ∏ s`.
On obtient `{1}`, `{1, 2}`, `{2, 3, 4}`, `{24, 26, 27, 28}`, … (voir `scripts/verifie_kim.py`).

Usage de l'IA : énoncé et preuve rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application), vérifiés par `lake build` et `#print axioms`.
Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

/-- Pour tous `x < y` dans `s`, `y - x` divise `x`. -/
def DiffDivise (s : Finset ℕ) : Prop :=
  ∀ x ∈ s, ∀ y ∈ s, x < y → y - x ∣ x

/-- Une étape de la construction : `s ↦ {P} ∪ {a + P : a ∈ s}` avec `P = ∏ s`. -/
def etape (s : Finset ℕ) : Finset ℕ :=
  insert (∏ a ∈ s, a) (s.image (· + ∏ a ∈ s, a))

lemma prod_pos_of_pos {s : Finset ℕ} (hpos : ∀ a ∈ s, 0 < a) : 0 < ∏ a ∈ s, a :=
  Finset.prod_pos hpos

lemma etape_pos {s : Finset ℕ} (hpos : ∀ a ∈ s, 0 < a) : ∀ a ∈ etape s, 0 < a := by
  intro a ha
  simp only [etape, Finset.mem_insert, Finset.mem_image] at ha
  rcases ha with rfl | ⟨b, -, rfl⟩
  · exact prod_pos_of_pos hpos
  · have := prod_pos_of_pos hpos
    omega

lemma etape_card {s : Finset ℕ} (hpos : ∀ a ∈ s, 0 < a) : (etape s).card = s.card + 1 := by
  have hnot : (∏ a ∈ s, a) ∉ s.image (· + ∏ a ∈ s, a) := by
    simp only [Finset.mem_image, not_exists, not_and]
    intro b hb h
    have := hpos b hb
    omega
  rw [etape, Finset.card_insert_of_notMem hnot,
    Finset.card_image_of_injective _ (add_left_injective _)]

lemma etape_diffDivise {s : Finset ℕ} (h : DiffDivise s) : DiffDivise (etape s) := by
  intro x hx y hy hxy
  simp only [etape, Finset.mem_insert, Finset.mem_image] at hx hy
  rcases hx with rfl | ⟨a, ha, rfl⟩ <;> rcases hy with rfl | ⟨b, hb, rfl⟩
  · exact absurd hxy (lt_irrefl _)
  · -- `x = P`, `y = b + P` : la différence vaut `b`, qui divise `P`.
    rw [Nat.add_sub_cancel]
    exact Finset.dvd_prod_of_mem _ hb
  · -- `x = a + P`, `y = P` : impossible car `a + P ≥ P`.
    omega
  · -- `x = a + P`, `y = b + P` : la différence `b - a` divise `a`, donc `P`, donc `a + P`.
    have hab : a < b := by omega
    rw [Nat.add_sub_add_right]
    have hda : b - a ∣ a := h a ha b hb hab
    exact dvd_add hda (dvd_trans hda (Finset.dvd_prod_of_mem _ ha))

/-- **Lemme 6 de Kim.** Pour tout `k`, il existe `k` entiers strictement positifs dont les
différences divisent le plus petit des deux termes. -/
theorem lemme6 (k : ℕ) :
    ∃ s : Finset ℕ, s.card = k ∧ (∀ a ∈ s, 0 < a) ∧ DiffDivise s := by
  induction k with
  | zero => exact ⟨∅, rfl, by simp, by simp [DiffDivise]⟩
  | succ k ih =>
    obtain ⟨s, hcard, hpos, hdiv⟩ := ih
    exact ⟨etape s, by rw [etape_card hpos, hcard], etape_pos hpos, etape_diffDivise hdiv⟩

end Erdos372Projet
