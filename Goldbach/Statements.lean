/-
  Goldbach/Statements.lean

  The statements under study. Nothing here is proved; this file is the
  "specification layer" so that every later theorem can be read against a
  single canonical phrasing.
-/

import Goldbach.Basic

namespace Goldbach

/-- **Binary Goldbach (strong form).** Every `n ≥ 2` gives a representation
`2 * n = p + q` with `p`, `q` prime. -/
def Goldbach : Prop := ∀ n, 2 ≤ n → ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = 2 * n

/-- **Half-range form.** Same, but with the summand `p` required to lie in `[2, n]`.
This is the form that a computation can decide, and it is *equivalent* to
`Goldbach` (see `goldbach_iff_half`), not merely implied by it. -/
def GoldbachHalf : Prop :=
  ∀ n, 2 ≤ n → ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = 2 * n ∧ p ≤ n

/-- Goldbach restricted to even numbers `≤ 2 * N`. -/
def GoldbachUpTo (N : Nat) : Prop :=
  ∀ n, 2 ≤ n → n ≤ N → ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = 2 * n

/-- Goldbach restricted to even numbers `≤ M`, phrased on the even numbers. -/
def GoldbachEvenUpTo (M : Nat) : Prop :=
  ∀ m, 4 ≤ m → Even m → m ≤ M → ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = m

/-- **Ternary Goldbach (weak form).** Every odd `m ≥ 7` is a sum of three primes. -/
def WeakGoldbach : Prop :=
  ∀ m, 7 ≤ m → Odd m → ∃ p q r, IsPrime p ∧ IsPrime q ∧ IsPrime r ∧ p + q + r = m

/-- Ternary Goldbach with an explicit bound, for use with verified computation. -/
def ThreePrimesUpTo (M : Nat) : Prop :=
  ∀ m, 7 ≤ m → m ≤ M → Odd m → ∃ p q r, IsPrime p ∧ IsPrime q ∧ IsPrime r ∧ p + q + r = m

end Goldbach
