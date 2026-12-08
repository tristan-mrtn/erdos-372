import Lean

/-!
# Audit: negative control for `leanchecker`

DELIBERATELY BROKEN: this file adds a false theorem `audit_false : 1 = 2` straight to the
environment with `Lean.addDecl` while the kernel type-check is disabled
(`debug.skipKernelTC`). `lean` accepts the file and writes an `.olean`; `leanchecker` must
reject that `.olean`. Used by `scripts/audit_leanchecker_neg.sh`, not part of the project.
-/

open Lean Elab Command

set_option debug.skipKernelTC true in
run_cmd do
  let one := mkNatLit 1
  let two := mkNatLit 2
  let ty := mkApp3 (mkConst ``Eq [Level.one]) (mkConst ``Nat) one two
  -- the "proof" is `rfl : 1 = 1`, which does not have type `1 = 2`
  let pf := mkApp2 (mkConst ``Eq.refl [Level.one]) (mkConst ``Nat) one
  liftCoreM <| addDecl <| .thmDecl
    { name := `audit_false, levelParams := [], type := ty, value := pf }
