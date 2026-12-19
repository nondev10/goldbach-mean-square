/-
  Goldbach/Verified.lean

  The finite instances.  `goldbachCheck N` is a Boolean predicate, so `native_decide`
  evaluates it with the compiler and hands the *result* back to the kernel; the
  reflection theorem `goldbachUpTo_of_check` converts that evaluation into a `Prop`.

  Trust note: `native_decide` closes the goal through `Lean.ofReduceBool`, i.e. it
  trusts the compiler's evaluation of the *closed* Boolean expression.  The
  reflection lemma itself is proved unconditionally.  `scripts/audit.ps1` prints the
  axiom set of every theorem here so the trust boundary is visible rather than
  asserted.
-/

import Goldbach.Compute
import Goldbach.Symmetry
import Goldbach.ThreePrimes

namespace Goldbach

/-- A small instance checked by the **kernel** alone (`decide`, no compiler): every even
number up to `2 * 1000` is a sum of two primes.  This is the trust floor: it holds even
if `native_decide` is unavailable on the machine. -/
theorem goldbach_up_to_1000 : GoldbachUpTo 1000 := goldbachUpTo_of_check (by decide)

/-- Every even number up to `2 * 20000` is a sum of two primes, checked by evaluation. -/
theorem goldbach_up_to_20000 : GoldbachUpTo 20000 := goldbachUpTo_of_check (by native_decide)

/-- The same fact in the "even number" formulation. -/
theorem goldbachEvenUpTo_40000 : GoldbachEvenUpTo (2 * 20000) :=
  (goldbachEvenUpTo_iff_upTo 20000).mpr goldbach_up_to_20000

/-- Consumer-facing form: every even `m` with `4 ≤ m ≤ 40000` is a sum of two primes. -/
theorem even_sum_of_two_primes {m : Nat} (hm4 : 4 ≤ m) (he : Even m) (hmM : m ≤ 2 * 20000) :
    ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = m :=
  goldbachEvenUpTo_40000 m hm4 he hmM

/-- The ternary statement follows for the corresponding range: every odd
`m ≤ 2 * 20000 + 3` with `m ≥ 7` is a sum of three primes. -/
theorem three_primes_up_to_40003 : ThreePrimesUpTo (2 * 20000 + 3) :=
  threePrimesUpTo_of_goldbachUpTo goldbach_up_to_20000

end Goldbach
