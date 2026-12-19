/-
  Goldbach/Verified.lean

  The finite instances.  `goldbachCheck N` is a Boolean predicate, and the reflection
  theorem `goldbachUpTo_of_check` (proved unconditionally in `Goldbach/Compute.lean`)
  converts a `true` evaluation into a `Prop`.  Hence a single `decide` closes
  `GoldbachUpTo N` for those `N` the kernel can afford.

  Cost measurements on Lean 4.37.1 (this machine, x86_64-w64-windows-gnu), for
  `goldbachCheck N = true` by kernel `decide`:

    N = 50    2.8 s
    N = 200   17.4 s
    N = 500   > 300 s (abandoned)

  The growth is quadratic-to-cubic in `N`: `goldbachCheck` runs `isPrimeB`, whose trial
  division is `Nat` remainder, and kernel reduction of `Nat` division is expensive.
  `native_decide` at the same `N` is no cheaper (the reduction, not the code generation,
  dominates), so this module deliberately stays at the kernel-affordable size and the
  numeric frontier beyond it is reported as *numerical evidence* in `docs/STATUS.md`,
  never as a theorem.  Raising the formal bound is listed as an open obligation in
  `docs/OBLIGATIONS.md`.

  Trust note: everything here is closed by the kernel alone; no `sorryAx`, no
  `Lean.ofReduceBool`, no custom axiom.  `scripts/audit.lean` prints the axiom set of
  every theorem below so the trust boundary is visible rather than asserted.
-/

import Goldbach.Compute
import Goldbach.Symmetry
import Goldbach.ThreePrimes
import Goldbach.Partners

namespace Goldbach

section
set_option maxRecDepth 1000000
set_option maxHeartbeats 0
/-- A small instance checked by the **kernel** alone: every even number up to `2 * 200`
is a sum of two primes.  This is the trust floor: it holds with no compiler, no
`native_decide`, and no axiom beyond Lean's own. -/
theorem goldbach_up_to_200 : GoldbachUpTo 200 := goldbachUpTo_of_check (by decide)
end

/-- The same fact in the "even number" formulation. -/
theorem goldbachEvenUpTo_400 : GoldbachEvenUpTo (2 * 200) :=
  (goldbachEvenUpTo_iff_upTo 200).mpr goldbach_up_to_200

/-- Consumer-facing form: every even `m` with `4 ≤ m ≤ 400` is a sum of two primes. -/
theorem even_sum_of_two_primes {m : Nat} (hm4 : 4 ≤ m) (he : Even m) (hmM : m ≤ 2 * 200) :
    ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = m :=
  goldbachEvenUpTo_400 m hm4 he hmM

/-- The ternary statement follows for the corresponding range: every odd `m` with
`7 ≤ m ≤ 2 * 200 + 3` is a sum of three primes. -/
theorem three_primes_up_to_403 : ThreePrimesUpTo (2 * 200 + 3) :=
  threePrimesUpTo_of_goldbachUpTo goldbach_up_to_200

/-- The same finite instance transported to the symmetric-pair picture: up to `2 * 200`,
the involution `p ↦ 2n - p` of `Goldbach/Symmetry.lean` never moves a prime off a partner
of `n`. -/
theorem partners_nonempty_200 (n : Nat) (hn : 2 ≤ n) (hnM : n ≤ 200) :
    (partners n).length ≠ 0 := by
  obtain ⟨p, q, hp, hq, hsum⟩ := goldbach_up_to_200 n hn hnM
  have hkey : ∃ r, r ≤ n ∧ IsPrime r ∧ IsPrime (2 * n - r) := by
    rcases Nat.le_total p q with hpq | hqp
    · refine ⟨p, by omega, hp, ?_⟩
      have : 2 * n - p = q := by omega
      rw [this]; exact hq
    · refine ⟨q, by omega, hq, ?_⟩
      have : 2 * n - q = p := by omega
      rw [this]; exact hp
  obtain ⟨r, hr_le, hr_p, hr_q⟩ := hkey
  have hmem : r ∈ partners n := (mem_partners (n := n) (p := r)).mpr ⟨hr_le, hr_p, hr_q⟩
  intro hnil
  rw [List.length_eq_zero_iff.mp hnil] at hmem
  simp at hmem

end Goldbach
