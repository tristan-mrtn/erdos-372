import FormalConjecturesForMathlib.Data.Nat.MaxPrimeFac
import Mathlib

/-!
# Lemme 8 de Kim (2020) : de deux premiers à un triplet décroissant

Soient `0 < x < y` avec `y - x ∣ x`, posons `c = y / (y - x)` et supposons `c + 1 ∣ M`.
Si `p = x * M * r + 1` et `q = y * M * r + 1` sont premiers et `r > y`, alors
`n = (x / (y - x)) * q` vérifie `P(n) = q > P(n+1) = p > P(n+2)`, et `n ≥ r`.

Avec `d = y - x` et `x = d * u` : `n = u * q`, `n + 1 = (u + 1) * p` et,
en écrivant `M = (u + 2) * K`, `n + 2 = (u + 2) * ((u + 1) * d * u * K * r + 1)`.

Usage de l'IA : énoncé et preuve rédigés par Claude Opus 5.5 (`claude-opus-5-5`, claude.ai,
effort réglé par l'application), vérifiés par `lake build` et `#print axioms`.
Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

open Nat

/-- **Lemme 8 de Kim.** -/
theorem lemme8 {x y M r n : ℕ} (hx : 0 < x) (hxy : x < y) (hd : y - x ∣ x)
    (hM : y / (y - x) + 1 ∣ M) (hMpos : 0 < M) (hr : y < r)
    (hp : (x * M * r + 1).Prime) (hq : (y * M * r + 1).Prime)
    (hn : n = x / (y - x) * (y * M * r + 1)) :
    maxPrimeFac n > maxPrimeFac (n + 1) ∧ maxPrimeFac (n + 1) > maxPrimeFac (n + 2) ∧ r ≤ n := by
  -- Paramétrage : `d = y - x`, `x = d * u`, `y = d * (u + 1)`, `M = (u + 2) * K`.
  obtain ⟨u, hu⟩ := hd
  set d := y - x with hd_def
  have hdpos : 0 < d := by omega
  have hy : y = d * (u + 1) := by
    have h1 : y = x + d := by omega
    rw [h1, hu]
    ring
  have hupos : 0 < u := by
    rcases Nat.eq_zero_or_pos u with h0 | h0
    · rw [h0, mul_zero] at hu
      omega
    · exact h0
  have hxd : x / d = u := by
    rw [hu]
    exact Nat.mul_div_cancel_left u hdpos
  have hyd : y / d = u + 1 := by
    rw [hy]
    exact Nat.mul_div_cancel_left _ hdpos
  rw [hyd] at hM
  obtain ⟨K, hK⟩ := hM
  have hKpos : 0 < K := by
    rcases Nat.eq_zero_or_pos K with h0 | h0
    · rw [h0, mul_zero] at hK
      omega
    · exact h0
  have hrpos : 0 < r := by omega
  -- Les trois factorisations.
  set p := x * M * r + 1 with hp_def
  set q := y * M * r + 1 with hq_def
  set t := (u + 1) * d * u * K * r + 1 with ht_def
  have h0 : n = u * q := by rw [hn, hxd]
  have h1 : n + 1 = (u + 1) * p := by
    rw [h0, hq_def, hp_def, hy, hu, hK]
    ring
  have h2 : n + 2 = (u + 2) * t := by
    rw [h0, hq_def, ht_def, hy, hK]
    ring
  -- Tailles utiles. On note `X = d * u * K * r`, de sorte que `p = X * (u + 2) + 1`.
  have hX0 : 0 < d * u * K * r :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hdpos hupos) hKpos) hrpos
  have hp_eq : p = d * u * K * r * (u + 2) + 1 := by
    rw [hp_def, hu, hK]
    ring
  have hq_eq : q = d * u * K * r * (u + 2) + d * K * r * (u + 2) + 1 := by
    rw [hq_def, hy, hK]
    ring
  have ht_eq : t = d * u * K * r * (u + 1) + 1 := by
    rw [ht_def]
    ring
  have hrX : r ≤ d * u * K * r :=
    Nat.le_mul_of_pos_left r (Nat.mul_pos (Nat.mul_pos hdpos hupos) hKpos)
  have hXY : d * u * K * r ≤ d * u * K * r * (u + 2) := Nat.le_mul_of_pos_right _ (by omega)
  have hZ : 0 < d * K * r * (u + 2) :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hdpos hKpos) hrpos) (by omega)
  have htX : d * u * K * r * (u + 1) < d * u * K * r * (u + 2) :=
    Nat.mul_lt_mul_of_pos_left (by omega) hX0
  have hyu : u + 1 ≤ y := by
    rw [hy]
    exact Nat.le_mul_of_pos_left _ hdpos
  have hpq : p < q := by omega
  have hu1p : u + 1 < p := by omega
  have hu2p : u + 2 < p := by omega
  have htp : t < p := by omega
  have huq : u < q := by omega
  have hrq : r < q := by omega
  -- Les plus grands facteurs premiers.
  have hPn : maxPrimeFac n = q := by
    rw [h0, maxPrimeFac_mul (by omega) (by omega), hq.maxPrimeFac_eq_self]
    exact max_eq_right (maxPrimeFac_le.trans huq.le)
  have hPn1 : maxPrimeFac (n + 1) = p := by
    rw [h1, maxPrimeFac_mul (by omega) (by omega), hp.maxPrimeFac_eq_self]
    exact max_eq_right (maxPrimeFac_le.trans hu1p.le)
  have hPn2 : maxPrimeFac (n + 2) < p := by
    rw [h2, maxPrimeFac_mul (by omega) (by omega)]
    exact max_lt (maxPrimeFac_le.trans_lt hu2p) (maxPrimeFac_le.trans_lt htp)
  refine ⟨?_, ?_, ?_⟩
  · rw [hPn, hPn1]
    exact hpq
  · rw [hPn1]
    exact hPn2
  · -- `n = u * q ≥ q > r`.
    calc r ≤ q := hrq.le
      _ ≤ u * q := Nat.le_mul_of_pos_left q hupos
      _ = n := h0.symm

end Erdos372Projet
