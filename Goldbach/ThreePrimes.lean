/-
  Goldbach/ThreePrimes.lean

  Strong Goldbach implies weak (ternary) Goldbach: an odd `m ≥ 7` is `3` plus an
  even number `≥ 4`, and `3` is prime.  This is the classical reduction, and the
  only place where the two conjectures touch.
-/

import Goldbach.Basic
import Goldbach.Statements

namespace Goldbach

/-- **Strong implies weak.** -/
theorem strong_implies_weak (h : Goldbach) : WeakGoldbach := by
  intro m hm7 hodd
  obtain ⟨k, hk⟩ := hodd
  obtain ⟨p, q, hp, hq, hsum⟩ := h (k - 1) (by omega)
  exact ⟨p, q, 3, hp, hq, isPrime_three, by omega⟩

/-- Bounded version of `strong_implies_weak`, with the index arithmetic exposed so it
can be fed by a verified finite computation. -/
theorem threePrimesUpTo_of_goldbachUpTo {N : Nat} (h : GoldbachUpTo N) : ThreePrimesUpTo (2 * N + 3) := by
  intro m hm7 hmM hodd
  obtain ⟨k, hk⟩ := hodd
  obtain ⟨p, q, hp, hq, hsum⟩ := h (k - 1) (by omega) (by omega)
  exact ⟨p, q, 3, hp, hq, isPrime_three, by omega⟩

end Goldbach
