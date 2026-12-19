/-
  Goldbach/Compute.lean

  Machine-checked finite verification.

  This file turns "check Goldbach up to `2 * N`" into a theorem of Lean: a
  decidable Boolean predicate is proved equal to `true` by evaluation, and a
  reflection lemma converts that fact into the `Prop`-valued statement.

  Nothing here is specific to Goldbach's conjecture: the same shape proves any
  finite instance of a `∀`-statement, which is exactly what a verified
  computation can contribute to an open problem.
-/

import Goldbach.Basic
import Goldbach.Statements
import Goldbach.Symmetry
import Goldbach.ThreePrimes

namespace Goldbach

/-! ## Primality, decided -/

/-- Trial-division primality test: `n ≥ 2` and no `m` with `2 ≤ m < n` divides `n`. -/
def isPrimeB (n : Nat) : Bool :=
  decide (2 ≤ n) && (List.range n).all (fun m => decide (m < 2) || (n % m != 0))

theorem isPrimeB_iff (n : Nat) : isPrimeB n = true ↔ IsPrime n := by
  constructor
  · intro h
    by_cases h2 : 2 ≤ n
    · have hall : (List.range n).all (fun m => decide (m < 2) || (n % m != 0)) = true := by
        simpa [isPrimeB, h2] using h
      refine ⟨h2, ?_⟩
      intro m hm2 hmlt hdvd
      have hmem : m ∈ List.range n := by
        simp only [List.mem_range]
        omega
      have hm' := List.all_eq_true.mp hall m hmem
      have hlt2 : decide (m < 2) = false := by
        have : ¬ (m < 2) := by omega
        simpa using this
      rw [hlt2] at hm'
      simp only [Bool.false_or] at hm'
      have hmod : n % m ≠ 0 := by simpa using hm'
      exact hmod (Nat.mod_eq_zero_of_dvd hdvd)
    · have hfalse : isPrimeB n = false := by simp [isPrimeB, h2]
      rw [hfalse] at h
      exact absurd h (by simp)
  · intro hp
    have h2 : 2 ≤ n := hp.1
    have hall : (List.range n).all (fun m => decide (m < 2) || (n % m != 0)) = true := by
      apply List.all_eq_true.mpr
      intro m hmem
      have hmn : m < n := by
        simpa only [List.mem_range] using hmem
      by_cases hm2 : m < 2
      · have htrue : decide (m < 2) = true := by simpa using hm2
        rw [htrue]
        rfl
      · have hm2' : 2 ≤ m := by omega
        have hndvd : ¬ m ∣ n := hp.2 m hm2' hmn
        have hmod : n % m ≠ 0 := fun hzero => hndvd (Nat.dvd_of_mod_eq_zero hzero)
        have hbfalse : decide (m < 2) = false := by
          have : ¬ (m < 2) := by omega
          simpa using this
        rw [hbfalse]
        have hb : (n % m != 0) = true := by simpa using hmod
        rw [hb]
        rfl

/-! ## The witness search -/

/-- Search for a Goldbach partition of `2 * n`, trying `p = lo, lo + 1, …` for `fuel` steps.
The two nested `if`s (rather than `&&`) keep the reflection proofs free of Boolean algebra. -/
def goldbachSearch (n : Nat) : Nat → Nat → Option (Nat × Nat)
  | 0, _ => none
  | fuel + 1, lo =>
    if isPrimeB lo then
      if isPrimeB (2 * n - lo) then some (lo, 2 * n - lo)
      else goldbachSearch n fuel (lo + 1)
    else goldbachSearch n fuel (lo + 1)

/-- The smallest half-range Goldbach summand of `2 * n`, searched over `p ∈ [2, n]`. -/
def goldbachWitness (n : Nat) : Option (Nat × Nat) := goldbachSearch n (n - 1) 2

theorem goldbachSearch_spec (n : Nat) :
    ∀ (fuel lo p q : Nat), goldbachSearch n fuel lo = some (p, q) →
      lo ≤ p ∧ p < lo + fuel ∧ IsPrime p ∧ IsPrime q ∧ q = 2 * n - p := by
  intro fuel
  induction fuel with
  | zero =>
    intro lo p q h
    unfold goldbachSearch at h
    cases h
  | succ f ih =>
    intro lo p q h
    unfold goldbachSearch at h
    by_cases hp : isPrimeB lo
    · rw [if_pos hp] at h
      by_cases hq : isPrimeB (2 * n - lo)
      · rw [if_pos hq] at h
        simp only [Option.some.injEq, Prod.mk.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        exact ⟨le_refl lo, by omega, isPrimeB_iff lo |>.mp hp, isPrimeB_iff (2 * n - lo) |>.mp hq, rfl⟩
      · rw [if_neg hq] at h
        obtain ⟨h1, h2, h3, h4, h5⟩ := ih (lo + 1) p q h
        exact ⟨by omega, by omega, h3, h4, h5⟩
    · rw [if_neg hp] at h
      obtain ⟨h1, h2, h3, h4, h5⟩ := ih (lo + 1) p q h
      exact ⟨by omega, by omega, h3, h4, h5⟩

/-- **Reflection for the search.** A successful search really returns a Goldbach partition,
with the first summand in the half range. -/
theorem goldbachWitness_spec {n p q : Nat} (h : goldbachWitness n = some (p, q)) :
    IsPrime p ∧ IsPrime q ∧ p + q = 2 * n ∧ p ≤ n := by
  unfold goldbachWitness at h
  obtain ⟨-, hplt, hp, hq, hsub⟩ := goldbachSearch_spec n (n - 1) 2 p q h
  have hp2n : p ≤ 2 * n := by omega
  refine ⟨hp, hq, ?_, by omega⟩
  omega

/-- A successful search always yields two primes summing to `2 * n`. -/
theorem goldbachWitness_isSome {n : Nat} (h : (goldbachWitness n).isSome = true) :
    ∃ p q, IsPrime p ∧ IsPrime q ∧ p + q = 2 * n := by
  cases hw : goldbachWitness n with
  | none => simp [hw] at h
  | some pq =>
    obtain ⟨p, q⟩ := pq
    have hs := goldbachWitness_spec hw
    exact ⟨p, q, hs.1, hs.2.1, hs.2.2.1⟩

/-! ## The finite check -/

/-- Check Goldbach for every even number `≤ 2 * N`, i.e. for every `n ≤ N`. -/
def goldbachCheck (N : Nat) : Bool :=
  (List.range (N + 1)).all (fun n => if n < 2 then true else (goldbachWitness n).isSome)

/-- **Reflection for the finite check.** A passing check proves the bounded statement. -/
theorem goldbachUpTo_of_check {N : Nat} (h : goldbachCheck N = true) : GoldbachUpTo N := by
  intro n hn2 hnN
  have hmem : n ∈ List.range (N + 1) := by
    simp only [List.mem_range]
    omega
  have hall := List.all_eq_true.mp h n hmem
  have hnlt : ¬ (n < 2) := by omega
  rw [if_neg hnlt] at hall
  exact goldbachWitness_isSome hall

end Goldbach
