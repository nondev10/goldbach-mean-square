/-
  Goldbach/Statement.lean

  The conjecture, and nothing else.

  This file has **no imports**.  It exists so that a claimed proof can be compared
  against a statement that cannot drift: whoever proves something, the audit is

      -- in a file that imports both:
      example : Statement.Goldbach -> Goldbach.Goldbach := by
        rwa [statement_iff_goldbach]

  (see `Goldbach/Statements.lean`, theorem `statement_iff_goldbach`).  The pattern is
  borrowed from the audit protocol used for large formalisation claims: isolate the
  statement, then check mechanically that the proved proposition *is* the intended one.
-/

namespace Goldbach.Statement

/-- `Prime n`: `n ≥ 2` and no `m` with `1 < m < n` divides `n`. -/
def Prime (n : Nat) : Prop := 2 ≤ n ∧ ∀ m, 1 < m → m < n → ¬ m ∣ n

/-- **Binary Goldbach conjecture.** For every `n ≥ 2`, the number `2 * n` is a sum of
two primes.  This is the statement; nothing here claims it is proved. -/
def Goldbach : Prop := ∀ n, 2 ≤ n → ∃ p q, Prime p ∧ Prime q ∧ p + q = 2 * n

end Goldbach.Statement
