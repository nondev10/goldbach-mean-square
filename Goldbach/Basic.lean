/-
  Goldbach/Basic.lean

  Parity and primality, from scratch, with no dependency beyond Lean's core library.
  This file is deliberately self-contained: `IsPrime` is defined by the
  "no proper divisor ≥ 2" condition, which is the form used by every later
  argument and which a trial-division test decides.
-/

namespace Goldbach

/-! ## Parity -/

/-- `Even n` means `n = 2 * k` for some `k`. -/
def Even (n : Nat) : Prop := ∃ k, n = 2 * k

/-- `Odd n` means `n = 2 * k + 1` for some `k`. -/
def Odd (n : Nat) : Prop := ∃ k, n = 2 * k + 1

theorem even_or_odd (n : Nat) : Even n ∨ Odd n := by
  induction n with
  | zero => exact Or.inl ⟨0, rfl⟩
  | succ k ih =>
    rcases ih with ⟨j, hj⟩ | ⟨j, hj⟩
    · exact Or.inr ⟨j, by omega⟩
    · exact Or.inl ⟨j + 1, by omega⟩

theorem even_two_mul (k : Nat) : Even (2 * k) := ⟨k, rfl⟩

theorem even_iff_two_dvd (n : Nat) : Even n ↔ 2 ∣ n := Iff.rfl

theorem odd_iff_exists (n : Nat) : Odd n ↔ ∃ k, n = 2 * k + 1 := Iff.rfl

/-- Shifting by one swaps parity. -/
theorem even_succ_iff_odd {n : Nat} : Even (n + 1) ↔ Odd n := by
  constructor
  · rintro ⟨k, hk⟩
    have hk' : 1 ≤ k := by omega
    exact ⟨k - 1, by omega⟩
  · rintro ⟨k, hk⟩
    exact ⟨k + 1, by omega⟩

/-! ## Primality -/

/-- `IsPrime n`: `n ≥ 2` and `n` admits no divisor `m` with `2 ≤ m < n`. -/
def IsPrime (n : Nat) : Prop := 2 ≤ n ∧ ∀ m, 2 ≤ m → m < n → ¬ m ∣ n

theorem isPrime_two : IsPrime 2 := by
  refine ⟨by omega, ?_⟩
  intro m _ hmlt
  omega

theorem isPrime_three : IsPrime 3 := by
  refine ⟨by omega, ?_⟩
  intro m hm2 hmlt hdvd
  obtain ⟨k, hk⟩ := hdvd
  have hm : m = 2 := by omega
  subst hm
  omega

theorem isPrime_ge_two {p : Nat} (hp : IsPrime p) : 2 ≤ p := hp.1

theorem not_isPrime_zero : ¬ IsPrime 0 := fun h => by have h2 := h.1; omega

theorem not_isPrime_one : ¬ IsPrime 1 := fun h => by have h2 := h.1; omega

/-- A prime has no divisor in the range `[2, p)`. -/
theorem isPrime_no_dvd {p m : Nat} (hp : IsPrime p) (hm2 : 2 ≤ m) (hmlt : m < p) : ¬ m ∣ p :=
  hp.2 m hm2 hmlt

/-- `2` is the only even prime. This is the key step turning "prime and even" into "equal to 2". -/
theorem prime_of_even {p : Nat} (hp : IsPrime p) (he : Even p) : p = 2 := by
  obtain ⟨k, hk⟩ := he
  have h2 : 2 ≤ p := hp.1
  rcases Nat.lt_or_ge 2 p with h2p | hle
  · have hdvd : 2 ∣ p := ⟨k, hk⟩
    exact absurd hdvd (hp.2 2 (Nat.le_refl 2) h2p)
  · omega

/-- Every prime other than `2` is odd. -/
theorem odd_of_ne_two {p : Nat} (hp : IsPrime p) (hne : p ≠ 2) : Odd p := by
  rcases even_or_odd p with he | ho
  · exact absurd (prime_of_even hp he) hne
  · exact ho

/-- An even number that is not `2` is not prime; contrapositive form used for parity splitting. -/
theorem not_isPrime_of_even_of_ne_two {p : Nat} (he : Even p) (hne : p ≠ 2) : ¬ IsPrime p :=
  fun hp => hne (prime_of_even hp he)

end Goldbach
