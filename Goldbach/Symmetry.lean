/-
  Goldbach/Symmetry.lean

  The reflection symmetry of Goldbach partitions.  `p + q = 2 * n` forces one of
  `p`, `q` into `[2, n]`, so a search over half the range loses nothing.  This is
  the formal justification for the computation in `Goldbach/Compute.lean`, and it
  is an equivalence, not an implication.
-/

import Goldbach.Basic
import Goldbach.Statements

namespace Goldbach

/-- In a partition of `2 * n`, at least one summand is `≤ n`. -/
theorem le_half_of_add_eq {p q n : Nat} (h : p + q = 2 * n) : p ≤ n ∨ q ≤ n := by
  by_cases hp : p ≤ n
  · exact Or.inl hp
  · right
    have hlt : n < p := by omega
    omega

/-- **Reflection.** Goldbach holds iff every even number has a partition whose
first summand is at most half the number. -/
theorem goldbach_iff_half : Goldbach ↔ GoldbachHalf := by
  constructor
  · intro h n hn
    obtain ⟨p, q, hp, hq, hsum⟩ := h n hn
    rcases le_half_of_add_eq hsum with hle | hle
    · exact ⟨p, q, hp, hq, hsum, hle⟩
    · exact ⟨q, p, hq, hp, by omega, hle⟩
  · intro h n hn
    obtain ⟨p, q, hp, hq, hsum, _⟩ := h n hn
    exact ⟨p, q, hp, hq, hsum⟩

/-- **Local–global.** Goldbach is the conjunction of its restrictions to all
initial segments.  This is the compactness statement behind "verify more and more". -/
theorem goldbach_iff_all_up_to : Goldbach ↔ ∀ N, GoldbachUpTo N := by
  constructor
  · intro h N n hn _
    exact h n hn
  · intro h n hn
    exact h n n hn (Nat.le_refl n)

theorem goldbachUpTo_mono {N M : Nat} (hNM : N ≤ M) (h : GoldbachUpTo M) : GoldbachUpTo N :=
  fun n hn hnN => h n hn (Nat.le_trans hnN hNM)

/-- The two bookkeeping forms of a bounded claim agree. -/
theorem goldbachEvenUpTo_iff_upTo (N : Nat) : GoldbachEvenUpTo (2 * N) ↔ GoldbachUpTo N := by
  constructor
  · intro h n hn hnN
    obtain ⟨p, q, hp, hq, hsum⟩ := h (2 * n) (by omega) ⟨n, by omega⟩ (by omega)
    exact ⟨p, q, hp, hq, hsum⟩
  · intro h m hm4 hme hmM
    obtain ⟨k, hk⟩ := hme
    obtain ⟨p, q, hp, hq, hsum⟩ := h k (by omega) (by omega)
    exact ⟨p, q, hp, hq, by omega⟩

end Goldbach
