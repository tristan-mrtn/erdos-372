import Erdos372

/-!
# Audit: dependency cone, axioms, kernel replay, negative controls

Run from `lean/` with `lake env lean audit/Cone.lean`.

1. Collects the transitive dependency cone of the main theorems (through types, values,
   constructors, recursor rules).
2. Reports axioms, `opaque`, `unsafe`/`partial` constants and `sorryAx` in the cone.
3. Replays exactly that cone into a fresh empty `Environment` with `Environment.replay`, so
   that the Lean kernel re-checks every declaration the main theorems depend on (Lean core,
   Mathlib, formal-conjectures and the project), whatever the `.olean` files claim.

NEGATIVE CONTROLS (this file contains deliberately broken declarations at the end:
`audit_bad_axiom`, `audit_uses_sorry`, `audit_uses_native`, and deliberately tampered
constants given to the replay). Expected: the tool flags them and the replay rejects the
tampered cones. Warnings about `sorry` in this file are intended.
-/

open Lean Meta

/-- Constants directly referenced by a constant. -/
def directRefs (ci : ConstantInfo) : Array Name := Id.run do
  let mut r := ci.type.getUsedConstants
  if let some v := ci.value? (allowOpaque := true) then r := r ++ v.getUsedConstants
  match ci with
  | .inductInfo i => r := r ++ i.ctors.toArray ++ i.all.toArray
  | .ctorInfo c => r := r.push c.induct
  | .recInfo c =>
    r := r ++ c.all.toArray
    for rule in c.rules do r := r ++ rule.rhs.getUsedConstants
  | _ => pure ()
  return r

/-- Transitive cone of `roots`. -/
partial def cone (env : Environment) (roots : List Name) : Std.HashMap Name ConstantInfo := Id.run do
  let mut seen : Std.HashMap Name ConstantInfo := {}
  let mut todo := roots
  while !todo.isEmpty do
    match todo with
    | [] => break
    | n :: rest =>
      todo := rest
      if seen.contains n then continue
      if let some ci := env.find? n then
        seen := seen.insert n ci
        todo := (directRefs ci).toList ++ todo
  return seen

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom" | .defnInfo _ => "def" | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "inductive"
  | .ctorInfo _ => "ctor" | .recInfo _ => "rec"

/-- Summary of a cone: sizes, axioms, flags. Returns the list of axiom names. -/
def report (env : Environment) (label : String) (c : Std.HashMap Name ConstantInfo) :
    IO (List Name) := do
  let axs := c.toList.filter (fun (_, ci) => ci matches .axiomInfo _) |>.map (·.1)
  let opq := c.toList.filter (fun (_, ci) => ci matches .opaqueInfo _) |>.map (·.1)
  let uns := c.toList.filter (fun (_, ci) => ci.isUnsafe || ci.isPartial) |>.map (·.1)
  let mut perMod : Std.HashMap String Nat := {}
  for (n, _) in c.toList do
    let m := match env.getModuleIdxFor? n with
      | some i => (env.header.moduleNames[i]!).getRoot.toString
      | none => "<current file>"
    perMod := perMod.insert m (perMod.getD m 0 + 1)
  IO.println s!"[{label}] cone size = {c.size}"
  IO.println s!"[{label}] by top-level module: {perMod.toList.toArray.qsort (·.1 < ·.1)}"
  IO.println s!"[{label}] axioms     : {axs.toArray.qsort Name.lt}"
  let opq' := opq.filter (fun n => !((n.toString.splitOn "wrapped._@").length > 1))
  IO.println s!"[{label}] opaque     : {opq.length} total, {opq.length - opq'.length} are `irreducible_def` wrappers; others: {opq'}"
  IO.println s!"[{label}] unsafe/partial: {uns}"
  IO.println s!"[{label}] mentions sorryAx: {c.contains ``sorryAx}"
  return axs

/-- Replay the cone into an empty environment; `true` iff the kernel accepted everything. -/
def replayOk (c : Std.HashMap Name ConstantInfo) : IO Bool := do
  try
    discard <| (← mkEmptyEnvironment).replay c
    return true
  catch e =>
    IO.println s!"    kernel rejected: {(toString e).splitOn "\n" |>.take 2}"
    return false

-- The real thing.
run_cmd do
  let env ← getEnv
  let roots := [``Erdos372Project.erdos_372, ``Erdos372Project.erdos_372_official]
  let c := cone env roots
  let axs ← report env "main" c
  let std := [``propext, ``Classical.choice, ``Quot.sound]
  IO.println s!"[main] only standard axioms: {axs.all (· ∈ std)}"
  -- cross-check with Lean's own collector
  let axs2 ← collectAxioms ``Erdos372Project.erdos_372
  IO.println s!"[main] Lean's collectAxioms: {axs2.qsort Name.lt}"
  -- the kernel replay
  let ok ← replayOk c
  IO.println s!"[main] kernel replay of the whole cone from an empty environment: {ok}"
  -- negative control 1: tampered value (theorem proved by a term of the wrong type)
  let t1 := c.get! ``Erdos372Project.triplet
  let v1 : TheoremVal := { name := t1.name, levelParams := t1.levelParams, type := t1.type, value := mkConst ``True.intro }
  let c1 := c.insert t1.name (.thmInfo v1)
  IO.println s!"[neg1] tampered value of `triplet` accepted? {← replayOk c1}  (expected false)"
  -- negative control 2: tampered statement (type replaced by `False`, value kept)
  let t2 := c.get! ``Erdos372Project.not_isPeak_and_isPeak_succ
  let .thmInfo v0 := t2 | throwError "expected a theorem"
  let v2 : TheoremVal := { name := t2.name, levelParams := t2.levelParams, type := mkConst ``False, value := v0.value }
  let c2 := c.insert t2.name (.thmInfo v2)
  IO.println s!"[neg2] tampered type of `not_isPeak_and_isPeak_succ` accepted? {← replayOk c2}  (expected false)"
  -- negative control 3: a cone with a missing constant is not silently accepted
  let c3 := c.erase ``Nat.maxPrimeFac
  IO.println s!"[neg3] cone with `Nat.maxPrimeFac` removed accepted? {← replayOk c3}  (expected false)"

-- Deliberately broken declarations, to check that the tooling above can see them.
axiom audit_bad_axiom : (1 : Nat) = 2
theorem audit_uses_axiom : (1 : Nat) = 2 := audit_bad_axiom
theorem audit_uses_sorry : (1 : Nat) = 2 := sorry
theorem audit_uses_native : 2 ^ 20 = 1048576 := by native_decide

run_cmd do
  let env ← getEnv
  for n in [``audit_uses_axiom, ``audit_uses_sorry, ``audit_uses_native,
            ``Erdos372.erdos_372] do
    let c := cone env [n]
    let axs ← report env s!"neg:{n}" c
    let std := [``propext, ``Classical.choice, ``Quot.sound]
    let flagged := axs.any (fun a => !(a ∈ std))
    IO.println s!"[neg:{n}] flagged as non-standard: {flagged} (expected true)"
