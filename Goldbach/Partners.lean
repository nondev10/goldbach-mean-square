/-
  Goldbach/Partners.lean

  The *set of partners* of `2 * n`, and the involution `p ↦ 2 * n - p` acting on it.

  This is the combinatorial skeleton that any proof of Goldbach has to move: the
  conjecture says the partner set is nonempty for every `n ≥ 2`, and the reflection
  `p ↦ 2n - p` is an involution with fixed points exactly on the diagonal `p = n`.
  The diagonal is inhabited exactly when `n` is prime, which is the only way a
  partition of an even number can be "unpaired".
-/

import Goldbach.Basic
import Goldbach.Statements
import Goldbach.Symmetry
import Goldbach.Compute

namespace Goldbach

/-- `isPartnerB n p` decides "`p` and `2 * n - p` are both prime".  Written with nested
`if`s so that reflection proofs never need Boolean algebra. -/
def isPartnerB (n p : Nat) : Bool :=
  if isPrimeB p then isPrimeB (2 * n - p) else false

/-- The partner set of `2 * n` as a list of all primes `p ≤ 2 * n` with `2 * n - p` prime. -/
def allPartners (n : Nat) : List Nat :=
  (List.range (2 * n + 1)).filter (isPartnerB n)

/-- The half-range partner set: primes `p ≤ n` with `2 * n - p` prime.  By the
reflection lemma this list is nonempty exactly when `2 * n` has a Goldbach partition. -/
def partners (n : Nat) : List Nat :=
  (List.range (n + 1)).filter (isPartnerB n)

theorem mem_filter_range_partners {n B p : Nat} :
    p ∈ (List.range (B + 1)).filter (isPartnerB n) ↔
      p ≤ B ∧ IsPrime p ∧ IsPrime (2 * n - p) := by
  rw [List.mem_filter, List.mem_range]
  constructor
  · rintro ⟨hlt, hb⟩
    have hp : isPrimeB p = true := by
      cases h : isPrimeB p with
      | false => simp [isPartnerB, h] at hb
      | true => rfl
    have hq : isPrimeB (2 * n - p) = true := by
      cases h : isPrimeB (2 * n - p) with
      | false => simp [isPartnerB, hp, h] at hb
      | true => rfl
    exact ⟨by omega, (isPrimeB_iff p).mp hp, (isPrimeB_iff (2 * n - p)).mp hq⟩
  · rintro ⟨hB, hp, hq⟩
    have h1 : isPrimeB p = true := (isPrimeB_iff p).mpr hp
    have h2 : isPrimeB (2 * n - p) = true := (isPrimeB_iff (2 * n - p)).mpr hq
    exact ⟨by omega, by simp [isPartnerB, h1, h2]⟩

theorem mem_allPartners {n p : Nat} :
    p ∈ allPartners n ↔ p ≤ 2 * n ∧ IsPrime p ∧ IsPrime (2 * n - p) := by
  unfold allPartners
  exact mem_filter_range_partners

theorem mem_partners {n p : Nat} :
    p ∈ partners n ↔ p ≤ n ∧ IsPrime p ∧ IsPrime (2 * n - p) := by
  unfold partners
  exact mem_filter_range_partners

/-- **The involution.**  `p ↦ 2 * n - p` maps the partner set of `2 * n` to itself. -/
theorem partner_involution {n p : Nat} (hp : p ∈ allPartners n) :
    2 * n - p ∈ allPartners n := by
  obtain ⟨hle, hpp, hpq⟩ := mem_allPartners.mp hp
  refine mem_allPartners.mpr ⟨by omega, hpq, ?_⟩
  have h : 2 * n - (2 * n - p) = p := by omega
  rw [h]
  exact hpp

/-- The diagonal of the involution is exactly the primality of `n`. -/
theorem self_mem_allPartners {n : Nat} : n ∈ allPartners n ↔ IsPrime n := by
  constructor
  · intro h
    exact (mem_allPartners.mp h).2.1
  · intro hp
    refine mem_allPartners.mpr ⟨by omega, hp, ?_⟩
    have h : 2 * n - n = n := by omega
    rw [h]
    exact hp

/-- **Goldbach, in partner form.**  The conjecture says exactly that the half-range
partner set of `2 * n` is never empty.  This is the single line that remains open:
everything else around it is proved here. -/
theorem goldbach_iff_partners_nonempty :
    Goldbach ↔ ∀ n, 2 ≤ n → ∃ p, p ∈ partners n := by
  rw [goldbach_iff_half]
  constructor
  · intro h n hn
    obtain ⟨p, q, hp, hq, hsum, hle⟩ := h n hn
    have hq' : IsPrime (2 * n - p) := by
      have hpq : 2 * n - p = q := by omega
      rw [hpq]
      exact hq
    exact ⟨p, mem_partners.mpr ⟨hle, hp, hq'⟩⟩
  · intro h n hn
    obtain ⟨p, hmem⟩ := h n hn
    obtain ⟨hle, hp, hq⟩ := mem_partners.mp hmem
    refine ⟨p, 2 * n - p, hp, hq, by omega, hle⟩

/-- The involution is its own inverse on the partner set: `2n - (2n - p) = p`. -/
theorem partner_involution_involutive {n p : Nat} (hp : p ∈ allPartners n) :
    2 * n - (2 * n - p) = p := by
  obtain ⟨hle, _, _⟩ := mem_allPartners.mp hp
  omega

/-- The only fixed point of the involution is the diagonal `p = n`. -/
theorem partner_fixed_iff {n p : Nat} : 2 * n - p = p <-> p = n := by
  constructor
  · intro h
    omega
  · intro h
    subst h
    omega

/-- Partner form of the conjecture, in the "nonempty list" idiom. -/
theorem goldbach_iff_partners_ne_nil :
    Goldbach <-> ∀ n, 2 ≤ n -> partners n ≠ [] := by
  rw [goldbach_iff_partners_nonempty]
  constructor
  · intro h n hn hnil
    obtain ⟨p, hp⟩ := h n hn
    rw [hnil] at hp
    exact List.not_mem_nil hp
  · intro h n hn
    exact List.exists_mem_of_ne_nil _ (h n hn)

end Goldbach
