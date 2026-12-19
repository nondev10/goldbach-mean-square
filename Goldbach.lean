/-
  Goldbach: a Lean 4 development around Goldbach's conjecture.

  Everything in this repository is proved from Lean's core library alone; there is
  no dependency on Mathlib or on any existing Goldbach formalisation.

  Audit (run `scripts/audit.lean`): every theorem below must report an axiom set
  contained in `{propext, Classical.choice, Quot.sound, Lean.ofReduceBool}`.
-/

import Goldbach.Statement
import Goldbach.Basic
import Goldbach.Statements
import Goldbach.Symmetry
import Goldbach.Refine
import Goldbach.ThreePrimes
import Goldbach.Compute
import Goldbach.Partners
import Goldbach.Counting
import Goldbach.Verified
