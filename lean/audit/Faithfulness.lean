import Erdos372

/-!
# Audit: faithfulness of the formal statement

Run from `lean/` with `lake env lean audit/Faithfulness.lean`.

1. The type of `Erdos372Project.erdos_372_official` and of `Erdos372Project.erdos_372` is
   structurally identical (as `Expr`) to the type of `Erdos372.erdos_372` of formal-conjectures,
   and the constants occurring in that statement are listed.
2. `Nat.maxPrimeFac` agrees, on `n ≥ 2`, with the mathematical definition (the greatest
   element of `{p | p.Prime ∧ p ∣ n}`) and with an independent brute-force function on
   `2 ≤ n < 400`; its junk values at `0` and `1` can only affect `n ∈ {0, 1}`, which a statement
   about an *infinite* set cannot see (formalized below).
3. A concrete witness (`n = 14`).

NEGATIVE CONTROLS (deliberately false or mutated statements; each must be reported unequal or
refuted): `≥` instead of `>`, shifted offsets, `Set.Finite`, `Nat.minFac` instead of
`Nat.maxPrimeFac`, and a wrong brute-force function.
-/

open Lean Meta Nat

def audit_fmt (b : Bool) : String := if b then "identical" else "DIFFERENT"

run_cmd do
  let env ← getEnv
  let fc := (env.find? ``Erdos372.erdos_372).get!.type
  let a := (env.find? ``Erdos372Project.erdos_372).get!.type
  let b := (env.find? ``Erdos372Project.erdos_372_official).get!.type
  IO.println s!"[statement] project erdos_372 vs formal-conjectures: {audit_fmt (a == fc)}"
  IO.println s!"[statement] project erdos_372_official vs formal-conjectures: {audit_fmt (b == fc)}"
  IO.println s!"[statement] constants in the formal-conjectures statement: {fc.getUsedConstants.qsort Name.lt}"
  IO.println s!"[statement] FC's maxPrimeFac lives in module: {env.header.moduleNames[(env.getModuleIdxFor? ``Nat.maxPrimeFac).get!]!}"
  IO.println s!"[statement] project defines its own maxPrimeFac/Infinite? {env.contains `Erdos372Project.maxPrimeFac}"

-- The statement itself, restated by hand, must be accepted at the FC type.
example : type_of% Erdos372.erdos_372 := Erdos372Project.erdos_372
example : {n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
    Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite := Erdos372Project.erdos_372_official

#print Nat.maxPrimeFac
#print axioms Nat.maxPrimeFac

-- ## Semantics of `Nat.maxPrimeFac`

/-- `maxPrimeFac n` is the greatest prime divisor of `n`, for `n ≥ 2`. -/
theorem audit_isGreatest {n : ℕ} (hn : 2 ≤ n) :
    IsGreatest {p : ℕ | p.Prime ∧ p ∣ n} (Nat.maxPrimeFac n) :=
  ⟨⟨Nat.prime_maxPrimeFac_of_one_lt n hn, Nat.maxPrimeFac_dvd⟩,
    fun _ hp => Nat.le_maxPrimeFac (by omega) hp.1 hp.2⟩

/-- The mathematical largest prime factor, with Lean's junk value `0` outside `n ≥ 2`. -/
noncomputable def audit_P (n : ℕ) : ℕ := sSup {p : ℕ | p.Prime ∧ p ∣ n}

theorem audit_eq {n : ℕ} (hn : 2 ≤ n) : Nat.maxPrimeFac n = audit_P n :=
  Nat.maxPrimeFac_eq_sSup (by omega)

/-- Independent brute force: largest `p ≤ n` with `p ∣ n` and `p` prime by trial division. -/
def audit_lpf (n : ℕ) : ℕ :=
  ((List.range (n + 1)).filter fun p =>
    2 ≤ p && n % p == 0 && (List.range p).all fun d => d < 2 || p % d != 0).foldl max 1

example : ∀ n < 400, 2 ≤ n → Nat.maxPrimeFac n = audit_lpf n := by decide +kernel

-- Negative control: a wrong function (smallest prime factor) is refuted by the same check.
example : ¬ (∀ n < 400, 2 ≤ n → Nat.maxPrimeFac n = Nat.minFac n) := by decide +kernel

-- Edge cases, as in the docstring of `Nat.maxPrimeFac`.
example : Nat.maxPrimeFac 0 = 0 := by decide +kernel
example : Nat.maxPrimeFac 1 = 1 := by decide +kernel

/-- Witness: `P(14) = 7 > P(15) = 5 > P(16) = 2`. -/
example : Nat.maxPrimeFac 14 > Nat.maxPrimeFac 15 ∧ Nat.maxPrimeFac 15 > Nat.maxPrimeFac 16 := by
  decide +kernel

#eval (List.range 120).filter fun n =>
  Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) && Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)

/-- The statement with the *mathematical* `P` (junk values `0`, `1` irrelevant) also follows:
the two sets differ at most in `{0, 1}`. -/
theorem audit_true_P :
    {n : ℕ | audit_P n > audit_P (n + 1) ∧ audit_P (n + 1) > audit_P (n + 2)}.Infinite := by
  have h := Erdos372Project.erdos_372
  have hfin : ({0, 1} : Set ℕ).Finite := Set.toFinite _
  refine (h.sdiff hfin).mono ?_
  intro n ⟨hn, hn01⟩
  have h2 : 2 ≤ n := by
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, not_or] at hn01; omega
  change _ ∧ _ at hn
  change audit_P n > audit_P (n + 1) ∧ audit_P (n + 1) > audit_P (n + 2)
  rwa [← audit_eq h2, ← audit_eq (by omega), ← audit_eq (by omega)]

#print axioms audit_true_P

-- ## Negative controls: mutated statements are structurally different from the real one

run_cmd do
  let env ← getEnv
  let fc := (env.find? ``Erdos372.erdos_372).get!.type
  let prop (stx : Lean.Syntax) : Elab.Command.CommandElabM Expr :=
    Elab.Command.liftTermElabM do
      let e ← Elab.Term.elabTerm stx (some (mkSort Level.zero))
      Elab.Term.synthesizeSyntheticMVarsNoPostponing
      instantiateMVars e
  let p0 ← prop (← `({n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite))
  let p1 ← prop (← `({n : ℕ | Nat.maxPrimeFac n ≥ Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Infinite))
  let p2 ← prop (← `({n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 3)}.Infinite))
  let p3 ← prop (← `({n : ℕ | Nat.maxPrimeFac n > Nat.maxPrimeFac (n + 1) ∧
      Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac (n + 2)}.Finite))
  let p4 ← prop (← `({n : ℕ | Nat.minFac n > Nat.minFac (n + 1) ∧
      Nat.minFac (n + 1) > Nat.minFac (n + 2)}.Infinite))
  IO.println s!"[control] hand-typed correct statement vs FC: {audit_fmt (p0 == fc)} (expected identical)"
  IO.println s!"[control] with ≥          : {audit_fmt (p1 == fc)} (expected DIFFERENT)"
  IO.println s!"[control] with n + 3      : {audit_fmt (p2 == fc)} (expected DIFFERENT)"
  IO.println s!"[control] Set.Finite      : {audit_fmt (p3 == fc)} (expected DIFFERENT)"
  IO.println s!"[control] Nat.minFac      : {audit_fmt (p4 == fc)} (expected DIFFERENT)"
