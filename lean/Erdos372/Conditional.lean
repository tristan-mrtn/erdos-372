import FormalConjectures.ErdosProblems.«372»

/-!
# Piste A : `erdos_372` sous l'hypothèse de Maynard (preuve de Kim, 2020)

Squelette : les `sorry` ci-dessous sont les tâches de la piste A (voir `docs/plan.md`).

Usage de l'IA : énoncé de l'hypothèse et squelette rédigés par Claude Opus 5.5 (`claude-opus-5-5`,
claude.ai, effort réglé par l'application), relus par Tristan Martin. Voir `docs/usage-ia.md`.
-/

namespace Erdos372Projet

/-- Cas particulier du théorème de Maynard (Polymath8b, k = 50) : pour 50 entiers
strictement croissants et positifs, une infinité de `r` rendent premières au moins deux
des formes `a i * r + 1`. Ces formes sont admissibles (`r = 0` donne `1` partout).
**À faire relire : l'hypothèse doit être exactement un énoncé démontré dans la littérature.** -/
def HypMaynard : Prop :=
  ∀ a : Fin 50 → ℕ, StrictMono a → 0 < a 0 →
    {r : ℕ | ∃ i j, i ≠ j ∧ (a i * r + 1).Prime ∧ (a j * r + 1).Prime}.Infinite

/-- Objectif de la piste A. -/
theorem erdos_372_of_maynard (h : HypMaynard) :
    {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite := by
  sorry

end Erdos372Projet
