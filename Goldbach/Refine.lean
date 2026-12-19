/-
  Goldbach/Refine.lean

  The odd-prime refinement: since `2` is the only even prime, a partition of an
  even number `≥ 6` can never use `2`.  Consequently Goldbach is equivalent to
  the statement that every even number `≥ 6` is a sum of two *odd* primes.
  The case `4 = 2 + 2` is the single exception, and it is what forces `n ≥ 3`
  in the statement below.
-/

import Goldbach.Basic
import Goldbach.Statements

namespace Goldbach

/-- **Odd-prime refinement.**
`Goldbach` holds iff every even number `2 * n ≥ 6` is a sum of two odd primes.

The content is the forward direction: if `2` divided one summand, the other would
be the even number `2 * n - 2`, hence equal to `2` by `prime_of_even`, forcing
`n = 2`, which the hypothesis `3 ≤ n` excludes. -/
theorem goldbach_iff_odd_primes :
    Goldbach ↔ ∀ n, 3 ≤ n → ∃ p q, IsPrime p ∧ IsPrime q ∧ Odd p ∧ Odd q ∧ p + q = 2 * n := by
  constructor
  · intro h n hn3
    obtain ⟨p, q, hp, hq, hsum⟩ := h n (by omega)
    have hpne : p ≠ 2 := by
      intro hpe
      have hq_even : Even q := ⟨n - 1, by omega⟩
      have hq2 : q = 2 := prime_of_even hq hq_even
      omega
    have hqne : q ≠ 2 := by
      intro hqe
      have hp_even : Even p := ⟨n - 1, by omega⟩
      have hp2 : p = 2 := prime_of_even hp hp_even
      omega
    exact ⟨p, q, hp, hq, odd_of_ne_two hp hpne, odd_of_ne_two hq hqne, hsum⟩
  · intro h n hn
    rcases Nat.lt_or_ge n 3 with h3 | h3
    · have hn2 : n = 2 := by omega
      subst hn2
      exact ⟨2, 2, isPrime_two, isPrime_two, rfl⟩
    · obtain ⟨p, q, hp, hq, _, _, hsum⟩ := h n h3
      exact ⟨p, q, hp, hq, hsum⟩

/-- Every even number `≥ 6` is a sum of two odd primes, assuming Goldbach. -/
theorem even_sum_of_two_odd_primes (h : Goldbach) {n : Nat} (hn3 : 3 ≤ n) :
    ∃ p q, IsPrime p ∧ IsPrime q ∧ Odd p ∧ Odd q ∧ p + q = 2 * n :=
  goldbach_iff_odd_primes.mp h n hn3

end Goldbach
